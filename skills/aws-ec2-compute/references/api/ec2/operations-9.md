---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 9/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeIpamPolicies`

- Describes one or more IPAM policies.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.
- HTTP: `POST /` with `Action=DescribeIpamPolicies`
- CLI: `aws ec2 describe-ipam-policies`
- boto3: `describe_ipam_policies` (client `ec2`)
- IAM actions: `ec2:DescribeIpamPolicies`

Request (`DescribeIpamPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the IPAM policy description. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamPolicyIds` | list<string> | no |  | The IDs of the IPAM policies to describe. |

Response (`DescribeIpamPoliciesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `IpamPolicies` | list<[IpamPolicy](shapes-11.md#ipampolicy)> |  | Information about the IPAM policies.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations. |

### `DescribeIpamPoolAllocations`

- Describes IPAM pool allocations. You can describe all allocations owned by you across all pools, or you can describe specific allocations by ID.<br>If you specify `IpamPoolAllocationIds`, the results include only the specified allocations. If you do not specify `IpamPoolAllocationIds`, the results include all allocations owned by you. You can use `Filters` to narrow the results.<br>Note:<br>This action returns only allocations directly owned by you. To view all allocations in a pool you own or that has been shared with you, including allocations owned by other accounts, use [GetIpamPoolAllocations](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetIpamPoolAllocations.html).
- HTTP: `POST /` with `Action=DescribeIpamPoolAllocations`
- CLI: `aws ec2 describe-ipam-pool-allocations`
- boto3: `describe_ipam_pool_allocations` (client `ec2`)
- IAM actions: `ec2:DescribeIpamPoolAllocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamPoolAllocations`, pageSize `MaxResults`

Request (`DescribeIpamPoolAllocationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolAllocationIds` | list<string> | no |  | The IDs of the IPAM pool allocations you want to describe. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html). |
| `MaxResults` | integer | no | range 1000..100000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeIpamPoolAllocationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPoolAllocations` | list<[IpamPoolAllocation](shapes-11.md#ipampoolallocation)> |  | Information about the IPAM pool allocations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeIpamPools`

- Get information about your IPAM pools.
- HTTP: `POST /` with `Action=DescribeIpamPools`
- CLI: `aws ec2 describe-ipam-pools`
- boto3: `describe_ipam_pools` (client `ec2`)
- IAM actions: `ec2:DescribeIpamPools`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamPools`, pageSize `MaxResults`

Request (`DescribeIpamPoolsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html). |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamPoolIds` | list<string> | no |  | The IDs of the IPAM pools you would like information on. |

Response (`DescribeIpamPoolsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `IpamPools` | list<[IpamPool](shapes-11.md#ipampool)> |  | Information about the IPAM pools. |

### `DescribeIpamPrefixListResolverTargets`

- Describes one or more IPAM prefix list resolver Targets. Use this operation to view the configuration and status of resolver targets.
- HTTP: `POST /` with `Action=DescribeIpamPrefixListResolverTargets`
- CLI: `aws ec2 describe-ipam-prefix-list-resolver-targets`
- boto3: `describe_ipam_prefix_list_resolver_targets` (client `ec2`)
- IAM actions: `ec2:DescribeIpamPrefixListResolverTargets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamPrefixListResolverTargets`, pageSize `MaxResults`

Request (`DescribeIpamPrefixListResolverTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to limit the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamPrefixListResolverTargetIds` | list<string> | no |  | The IDs of the IPAM prefix list resolver Targets to describe. If not specified, all targets in your account are described. |
| `IpamPrefixListResolverId` | string | no |  | The ID of the IPAM prefix list resolver to filter targets by. Only targets associated with this resolver will be returned. |

Response (`DescribeIpamPrefixListResolverTargetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `IpamPrefixListResolverTargets` | list<[IpamPrefixListResolverTarget](shapes-11.md#ipamprefixlistresolvertarget)> |  | Information about the IPAM prefix list resolver Targets. |

### `DescribeIpamPrefixListResolvers`

- Describes one or more IPAM prefix list resolvers. Use this operation to view the configuration, status, and properties of your resolvers.
- HTTP: `POST /` with `Action=DescribeIpamPrefixListResolvers`
- CLI: `aws ec2 describe-ipam-prefix-list-resolvers`
- boto3: `describe_ipam_prefix_list_resolvers` (client `ec2`)
- IAM actions: `ec2:DescribeIpamPrefixListResolvers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamPrefixListResolvers`, pageSize `MaxResults`

Request (`DescribeIpamPrefixListResolversRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters to limit the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamPrefixListResolverIds` | list<string> | no |  | The IDs of the IPAM prefix list resolvers to describe. If not specified, all resolvers in your account are described. |

Response (`DescribeIpamPrefixListResolversResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `IpamPrefixListResolvers` | list<[IpamPrefixListResolver](shapes-11.md#ipamprefixlistresolver)> |  | Information about the IPAM prefix list resolvers. |

### `DescribeIpamResourceDiscoveries`

- Describes IPAM resource discoveries. A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.
- HTTP: `POST /` with `Action=DescribeIpamResourceDiscoveries`
- CLI: `aws ec2 describe-ipam-resource-discoveries`
- boto3: `describe_ipam_resource_discoveries` (client `ec2`)
- IAM actions: `ec2:DescribeIpamResourceDiscoveries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamResourceDiscoveries`, pageSize `MaxResults`

Request (`DescribeIpamResourceDiscoveriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryIds` | list<string> | no |  | The IPAM resource discovery IDs. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of resource discoveries to return in one page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The resource discovery filters. |

Response (`DescribeIpamResourceDiscoveriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceDiscoveries` | list<[IpamResourceDiscovery](shapes-11.md#ipamresourcediscovery)> |  | The resource discoveries. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeIpamResourceDiscoveryAssociations`

- Describes resource discovery association with an Amazon VPC IPAM. An associated resource discovery is a resource discovery that has been associated with an IPAM..
- HTTP: `POST /` with `Action=DescribeIpamResourceDiscoveryAssociations`
- CLI: `aws ec2 describe-ipam-resource-discovery-associations`
- boto3: `describe_ipam_resource_discovery_associations` (client `ec2`)
- IAM actions: `ec2:DescribeIpamResourceDiscoveryAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamResourceDiscoveryAssociations`, pageSize `MaxResults`

Request (`DescribeIpamResourceDiscoveryAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryAssociationIds` | list<string> | no |  | The resource discovery association IDs. |
| `NextToken` | string | no |  | Specify the pagination token from a previous request to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of resource discovery associations to return in one page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The resource discovery association filters. |

Response (`DescribeIpamResourceDiscoveryAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceDiscoveryAssociations` | list<[IpamResourceDiscoveryAssociation](shapes-11.md#ipamresourcediscoveryassociation)> |  | The resource discovery associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeIpamScopes`

- Get information about your IPAM scopes.
- HTTP: `POST /` with `Action=DescribeIpamScopes`
- CLI: `aws ec2 describe-ipam-scopes`
- boto3: `describe_ipam_scopes` (client `ec2`)
- IAM actions: `ec2:DescribeIpamScopes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpamScopes`, pageSize `MaxResults`

Request (`DescribeIpamScopesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html). |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamScopeIds` | list<string> | no |  | The IDs of the scopes you want information on. |

Response (`DescribeIpamScopesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `IpamScopes` | list<[IpamScope](shapes-11.md#ipamscope)> |  | The scopes you want information on. |

### `DescribeIpams`

- Get information about your IPAM pools.<br>For more information, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=DescribeIpams`
- CLI: `aws ec2 describe-ipams`
- boto3: `describe_ipams` (client `ec2`)
- IAM actions: `ec2:DescribeIpams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Ipams`, pageSize `MaxResults`

Request (`DescribeIpamsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters for the request. For more information about filtering, see [Filtering CLI output](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.html). |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token for the next page of results. |
| `IpamIds` | list<string> | no |  | The IDs of the IPAMs you want information on. |

Response (`DescribeIpamsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `Ipams` | list<[Ipam](shapes-11.md#ipam)> |  | Information about the IPAMs. |

### `DescribeIpv6Pools`

- Describes your IPv6 address pools.
- HTTP: `POST /` with `Action=DescribeIpv6Pools`
- CLI: `aws ec2 describe-ipv6-pools`
- boto3: `describe_ipv6_pools` (client `ec2`)
- IAM actions: `ec2:DescribeIpv6Pools`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Ipv6Pools`, pageSize `MaxResults`

Request (`DescribeIpv6PoolsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolIds` | list<string> | no |  | The IDs of the IPv6 address pools. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |

Response (`DescribeIpv6PoolsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipv6Pools` | list<[Ipv6Pool](shapes-11.md#ipv6pool)> |  | Information about the IPv6 address pools. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeKeyPairs`

- Describes the specified key pairs or all of your key pairs.<br>For more information about key pairs, see [Amazon EC2 key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeKeyPairs`
- CLI: `aws ec2 describe-key-pairs`
- boto3: `describe_key_pairs` (client `ec2`)
- IAM actions: `ec2:DescribeKeyPairs`

Request (`DescribeKeyPairsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyNames` | list<string> | no |  | The key pair names.<br>Default: Describes all of your key pairs. |
| `KeyPairIds` | list<string> | no |  | The IDs of the key pairs. |
| `IncludePublicKey` | boolean | no |  | If `true`, the public key material is included in the response.<br>Default: `false` |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `key-pair-id` - The ID of the key pair.<br>- `fingerprint` - The fingerprint of the key pair.<br>- `key-name` - The name of the key pair.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |

Response (`DescribeKeyPairsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyPairs` | list<[KeyPairInfo](shapes-11.md#keypairinfo)> |  | Information about the key pairs. |

Example from the model (`smithy.api#examples` of `DescribeKeyPairs`, lines 49109-49125 of the model file, verbatim): To display a key pair

```json
          {
            "title": "To display a key pair",
            "documentation": "This example displays the fingerprint for the specified key.",
            "input": {
              "KeyNames": [
                "my-key-pair"
              ]
            },
            "output": {
              "KeyPairs": [
                {
                  "KeyName": "my-key-pair",
                  "KeyFingerprint": "1f:51:ae:28:bf:89:e9:d8:1f:25:5d:37:2d:7d:b8:ca:9f:f5:f1:6f"
                }
              ]
            }
          }
```

### `DescribeLaunchTemplateVersions`

- Describes one or more versions of a specified launch template. You can describe all versions, individual versions, or a range of versions. You can also describe all the latest versions or all the default versions of all the launch templates in your account.
- HTTP: `POST /` with `Action=DescribeLaunchTemplateVersions`
- CLI: `aws ec2 describe-launch-template-versions`
- boto3: `describe_launch_template_versions` (client `ec2`)
- IAM actions: `ec2:DescribeLaunchTemplateVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LaunchTemplateVersions`, pageSize `MaxResults`

Request (`DescribeLaunchTemplateVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>To describe one or more versions of a specified launch template, you must specify either the launch template ID or the launch template name, but not both.<br>To describe all the latest or default launch template versions in your account, you must omit this parameter. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template.<br>To describe one or more versions of a specified launch template, you must specify either the launch template name or the launch template ID, but not both.<br>To describe all the latest or default launch template versions in your account, you must omit this parameter. |
| `Versions` | list<string> | no |  | One or more versions of the launch template. Valid values depend on whether you are describing a specified launch template (by ID or name) or all launch templates in your account.<br>To describe one or more versions of a specified launch template, valid values are `$Latest`, `$Default`, and numbers.<br>To describe all launch templates in your account that are defined as the latest version, the valid value is `$Latest`. To describe all launch templates in your account that are defined as the default version, the valid value is `$Default`. You can specify `$Latest` and `$Default` in the same request. You cannot specify numbers. |
| `MinVersion` | string | no |  | The version number after which to describe launch template versions. |
| `MaxVersion` | string | no |  | The version number up to which to describe launch template versions. |
| `NextToken` | string | no |  | The token to request the next page of results. |
| `MaxResults` | integer | no |  | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. This value can be between 1 and 200. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `create-time` - The time the launch template version was created.<br>- `ebs-optimized` - A boolean that indicates whether the instance is optimized for Amazon EBS I/O.<br>- `http-endpoint` - Indicates whether the HTTP metadata endpoint on your instances is enabled (`enabled` \| `disabled`).<br>- `http-protocol-ipv4` - Indicates whether the IPv4 endpoint for the instance metadata service is enabled (`enabled` \| `disabled`).<br>- `host-resource-group-arn` - The ARN of the host resource group in which to launch the instances.<br>- `http-tokens` - The state of token usage for your instance metadata requests (`optional` \| `required`).<br>- `iam-instance-profile` - The ARN of the IAM instance profile.<br>- `image-id` - The ID of the AMI.<br>- `instance-type` - The instance type.<br>- `is-default-version` - A boolean that indicates whether the launch template version is the default version.<br>- `kernel-id` - The kernel ID.<br>- `license-configuration-arn` - The ARN of the license configuration.<br>- `network-card-index` - The index of the network card.<br>- `ram-disk-id` - The RAM disk ID. |
| `ResolveAlias` | boolean | no |  | If `true`, and if a Systems Manager parameter is specified for `ImageId`, the AMI ID is displayed in the response for `imageId`.<br>If `false`, and if a Systems Manager parameter is specified for `ImageId`, the parameter is displayed in the response for `imageId`.<br>For more information, see [Use a Systems Manager parameter instead of an AMI ID](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#use-an-ssm-parameter-instead-of-an-ami-id) in the Amazon EC2 User Guide.<br>Default: `false` |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |

Response (`DescribeLaunchTemplateVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchTemplateVersions` | list<[LaunchTemplateVersion](shapes-14.md#launchtemplateversion)> |  | Information about the launch template versions. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeLaunchTemplateVersions`, lines 49225-49282 of the model file, verbatim): To describe the versions for a launch template

```json
          {
            "title": "To describe the versions for a launch template",
            "documentation": "This example describes the versions for the specified launch template.",
            "input": {
              "LaunchTemplateId": "068f72b72934aff71"
            },
            "output": {
              "LaunchTemplateVersions": [
                {
                  "LaunchTemplateId": "lt-068f72b72934aff71",
                  "LaunchTemplateName": "Webservers",
                  "VersionNumber": 2,
                  "CreatedBy": "arn:aws:iam::123456789102:root",
                  "LaunchTemplateData": {
                    "KeyName": "kp-us-east",
                    "ImageId": "ami-6057e21a",
                    "InstanceType": "t2.medium",
                    "NetworkInterfaces": [
                      {
                        "SubnetId": "subnet-1a2b3c4d",
                        "DeviceIndex": 0,
                        "Groups": [
                          "sg-7c227019"
                        ]
                      }
                    ]
                  },
                  "DefaultVersion": false,
                  "CreateTime": "2017-11-20T13:12:32.000Z"
                },
                {
                  "LaunchTemplateId": "lt-068f72b72934aff71",
                  "LaunchTemplateName": "Webservers",
                  "VersionNumber": 1,
                  "CreatedBy": "arn:aws:iam::123456789102:root",
                  "LaunchTemplateData": {
                    "UserData": "",
                    "KeyName": "kp-us-east",
                    "ImageId": "ami-aabbcc11",
                    "InstanceType": "t2.medium",
                    "NetworkInterfaces": [
                      {
                        "SubnetId": "subnet-7b16de0c",
                        "DeviceIndex": 0,
                        "DeleteOnTermination": false,
                        "Groups": [
                          "sg-7c227019"
                        ],
                        "AssociatePublicIpAddress": true
                      }
                    ]
                  },
                  "DefaultVersion": true,
                  "CreateTime": "2017-11-20T12:52:33.000Z"
                }
              ]
            }
          }
```

### `DescribeLaunchTemplates`

- Describes one or more launch templates.
- HTTP: `POST /` with `Action=DescribeLaunchTemplates`
- CLI: `aws ec2 describe-launch-templates`
- boto3: `describe_launch_templates` (client `ec2`)
- IAM actions: `ec2:DescribeLaunchTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LaunchTemplates`, pageSize `MaxResults`

Request (`DescribeLaunchTemplatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `LaunchTemplateIds` | list<string> | no |  | One or more launch template IDs. |
| `LaunchTemplateNames` | list<string> | no |  | One or more launch template names. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `create-time` - The time the launch template was created.<br>- `launch-template-name` - The name of the launch template.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `NextToken` | string | no |  | The token to request the next page of results. |
| `MaxResults` | integer | no | range 1..200 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. This value can be between 1 and 200. |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |

Response (`DescribeLaunchTemplatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchTemplates` | list<[LaunchTemplate](shapes-11.md#launchtemplate)> |  | Information about the launch templates. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeLaunchTemplates`, lines 49403-49423 of the model file, verbatim): To describe a launch template

```json
          {
            "title": "To describe a launch template",
            "documentation": "This example describes the specified launch template.",
            "input": {
              "LaunchTemplateIds": [
                "lt-01238c059e3466abc"
              ]
            },
            "output": {
              "LaunchTemplates": [
                {
                  "LatestVersionNumber": 1,
                  "LaunchTemplateName": "my-template",
                  "LaunchTemplateId": "lt-01238c059e3466abc",
                  "CreatedBy": "arn:aws:iam::123456789012:root",
                  "CreateTime": "2018-01-16T04:32:57.000Z",
                  "DefaultVersionNumber": 1
                }
              ]
            }
          }
```

### `DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations`

- Describes the associations between virtual interface groups and local gateway route tables.
- HTTP: `POST /` with `Action=DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations`
- CLI: `aws ec2 describe-local-gateway-route-table-virtual-interface-group-associations`
- boto3: `describe_local_gateway_route_table_virtual_interface_group_associations` (client `ec2`)
- IAM actions: `ec2:DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LocalGatewayRouteTableVirtualInterfaceGroupAssociations`, pageSize `MaxResults`

Request (`DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableVirtualInterfaceGroupAssociationIds` | list<string> | no |  | The IDs of the associations. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `local-gateway-id` - The ID of a local gateway.<br>- `local-gateway-route-table-arn` - The Amazon Resource Name (ARN) of the local gateway route table for the virtual interface group.<br>- `local-gateway-route-table-id` - The ID of the local gateway route table.<br>- `local-gateway-route-table-virtual-interface-group-association-id` - The ID of the association.<br>- `local-gateway-route-table-virtual-interface-group-id` - The ID of the virtual interface group.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the local gateway virtual interface group association.<br>- `state` - The state of the association. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTableVirtualInterfaceGroupAssociations` | list<[LocalGatewayRouteTableVirtualInterfaceGroupAssociation](shapes-11.md#localgatewayroutetablevirtualinterfacegroupassociation)> |  | Information about the associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeLocalGatewayRouteTableVpcAssociations`

- Describes the specified associations between VPCs and local gateway route tables.
- HTTP: `POST /` with `Action=DescribeLocalGatewayRouteTableVpcAssociations`
- CLI: `aws ec2 describe-local-gateway-route-table-vpc-associations`
- boto3: `describe_local_gateway_route_table_vpc_associations` (client `ec2`)
- IAM actions: `ec2:DescribeLocalGatewayRouteTableVpcAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LocalGatewayRouteTableVpcAssociations`, pageSize `MaxResults`

Request (`DescribeLocalGatewayRouteTableVpcAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableVpcAssociationIds` | list<string> | no |  | The IDs of the associations. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `local-gateway-id` - The ID of a local gateway.<br>- `local-gateway-route-table-arn` - The Amazon Resource Name (ARN) of the local gateway route table for the association.<br>- `local-gateway-route-table-id` - The ID of the local gateway route table.<br>- `local-gateway-route-table-vpc-association-id` - The ID of the association.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the local gateway route table for the association.<br>- `state` - The state of the association.<br>- `vpc-id` - The ID of the VPC. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeLocalGatewayRouteTableVpcAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTableVpcAssociations` | list<[LocalGatewayRouteTableVpcAssociation](shapes-11.md#localgatewayroutetablevpcassociation)> |  | Information about the associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeLocalGatewayRouteTables`

- Describes one or more local gateway route tables. By default, all local gateway route tables are described. Alternatively, you can filter the results.
- HTTP: `POST /` with `Action=DescribeLocalGatewayRouteTables`
- CLI: `aws ec2 describe-local-gateway-route-tables`
- boto3: `describe_local_gateway_route_tables` (client `ec2`)
- IAM actions: `ec2:DescribeLocalGatewayRouteTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LocalGatewayRouteTables`, pageSize `MaxResults`

Request (`DescribeLocalGatewayRouteTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableIds` | list<string> | no |  | The IDs of the local gateway route tables. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `local-gateway-id` - The ID of a local gateway.<br>- `local-gateway-route-table-arn` - The Amazon Resource Name (ARN) of the local gateway route table.<br>- `local-gateway-route-table-id` - The ID of a local gateway route table.<br>- `outpost-arn` - The Amazon Resource Name (ARN) of the Outpost.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the local gateway route table.<br>- `state` - The state of the local gateway route table. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeLocalGatewayRouteTablesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTables` | list<[LocalGatewayRouteTable](shapes-11.md#localgatewayroutetable)> |  | Information about the local gateway route tables. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeLocalGatewayVirtualInterfaceGroups`

- Describes the specified local gateway virtual interface groups.
- HTTP: `POST /` with `Action=DescribeLocalGatewayVirtualInterfaceGroups`
- CLI: `aws ec2 describe-local-gateway-virtual-interface-groups`
- boto3: `describe_local_gateway_virtual_interface_groups` (client `ec2`)
- IAM actions: `ec2:DescribeLocalGatewayVirtualInterfaceGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LocalGatewayVirtualInterfaceGroups`, pageSize `MaxResults`

Request (`DescribeLocalGatewayVirtualInterfaceGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayVirtualInterfaceGroupIds` | list<string> | no |  | The IDs of the virtual interface groups. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `local-gateway-id` - The ID of a local gateway.<br>- `local-gateway-virtual-interface-group-id` - The ID of the virtual interface group.<br>- `local-gateway-virtual-interface-id` - The ID of the virtual interface.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the local gateway virtual interface group. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeLocalGatewayVirtualInterfaceGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayVirtualInterfaceGroups` | list<[LocalGatewayVirtualInterfaceGroup](shapes-11.md#localgatewayvirtualinterfacegroup)> |  | The virtual interface groups. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeLocalGatewayVirtualInterfaces`

- Describes the specified local gateway virtual interfaces.
- HTTP: `POST /` with `Action=DescribeLocalGatewayVirtualInterfaces`
- CLI: `aws ec2 describe-local-gateway-virtual-interfaces`
- boto3: `describe_local_gateway_virtual_interfaces` (client `ec2`)
- IAM actions: `ec2:DescribeLocalGatewayVirtualInterfaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LocalGatewayVirtualInterfaces`, pageSize `MaxResults`

Request (`DescribeLocalGatewayVirtualInterfacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayVirtualInterfaceIds` | list<string> | no |  | The IDs of the virtual interfaces. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `local-address` - The local address.<br>- `local-bgp-asn` - The Border Gateway Protocol (BGP) Autonomous System Number (ASN) of the local gateway.<br>- `local-gateway-id` - The ID of the local gateway.<br>- `local-gateway-virtual-interface-id` - The ID of the virtual interface.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the local gateway virtual interface.<br>- `peer-address` - The peer address.<br>- `peer-bgp-asn` - The peer BGP ASN.<br>- `vlan` - The ID of the VLAN. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeLocalGatewayVirtualInterfacesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayVirtualInterfaces` | list<[LocalGatewayVirtualInterface](shapes-11.md#localgatewayvirtualinterface)> |  | Information about the virtual interfaces. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeLocalGateways`

- Describes one or more local gateways. By default, all local gateways are described. Alternatively, you can filter the results.
- HTTP: `POST /` with `Action=DescribeLocalGateways`
- CLI: `aws ec2 describe-local-gateways`
- boto3: `describe_local_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeLocalGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LocalGateways`, pageSize `MaxResults`

Request (`DescribeLocalGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayIds` | list<string> | no |  | The IDs of the local gateways. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `local-gateway-id` - The ID of a local gateway.<br>- `outpost-arn` - The Amazon Resource Name (ARN) of the Outpost.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the local gateway.<br>- `state` - The state of the association. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeLocalGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGateways` | list<[LocalGateway](shapes-11.md#localgateway)> |  | Information about the local gateways. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeLockedSnapshots`

- Describes the lock status for a snapshot.
- HTTP: `POST /` with `Action=DescribeLockedSnapshots`
- CLI: `aws ec2 describe-locked-snapshots`
- boto3: `describe_locked_snapshots` (client `ec2`)
- IAM actions: `ec2:DescribeLockedSnapshots`

Request (`DescribeLockedSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `lock-state` - The state of the snapshot lock (`compliance-cooloff` \| `governance` \| `compliance` \| `expired`). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `SnapshotIds` | list<string> | no |  | The IDs of the snapshots for which to view the lock status. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeLockedSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshots` | list<[LockedSnapshotsInfo](shapes-7.md#lockedsnapshotsinfo)> |  | Information about the snapshots. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeMacHosts`

- Describes the specified EC2 Mac Dedicated Host or all of your EC2 Mac Dedicated Hosts.
- HTTP: `POST /` with `Action=DescribeMacHosts`
- CLI: `aws ec2 describe-mac-hosts`
- boto3: `describe_mac_hosts` (client `ec2`)
- IAM actions: `ec2:DescribeMacHosts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MacHosts`, pageSize `MaxResults`

Request (`DescribeMacHostsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `availability-zone` - The Availability Zone of the EC2 Mac Dedicated Host.<br>- `instance-type` - The instance type size that the EC2 Mac Dedicated Host is configured to support. |
| `HostIds` | list<string> | no |  | The IDs of the EC2 Mac Dedicated Hosts. |
| `MaxResults` | integer | no | range 5..500 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned `nextToken` value. This value can be between 5 and 500. If `maxResults` is given a larger value than 500, you receive an error. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |

Response (`DescribeMacHostsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MacHosts` | list<[MacHost](shapes-7.md#machost)> |  | Information about the EC2 Mac Dedicated Hosts. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. |

### `DescribeMacModificationTasks`

- Describes a System Integrity Protection (SIP) modification task or volume ownership delegation task for an Amazon EC2 Mac instance. For more information, see [Configure SIP for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/mac-sip-settings.html#mac-sip-configure) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeMacModificationTasks`
- CLI: `aws ec2 describe-mac-modification-tasks`
- boto3: `describe_mac_modification_tasks` (client `ec2`)
- IAM actions: `ec2:DescribeMacModificationTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MacModificationTasks`, pageSize `MaxResults`

Request (`DescribeMacModificationTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | Specifies one or more filters for the request:<br>- `instance-id` - The ID of the instance for which the task was created.<br>- `task-state` - The state of the task (`successful` \| `failed` \| `in-progress` \| `pending`).<br>- `mac-system-integrity-protection-configuration.sip-status` - The overall SIP state requested in the task (`enabled` \| `disabled`).<br>- `start-time` - The date and time the task was created.<br>- `task-type` - The type of task (`sip-modification` \| `volume-ownership-delegation`). |
| `MacModificationTaskIds` | list<string> | no |  | The ID of task. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned `nextToken` value. This value can be between 5 and 500. If `maxResults` is given a larger value than 500, you receive an error. |
| `NextToken` | string | no |  | The token to use to retrieve the next page of results. |

Response (`DescribeMacModificationTasksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MacModificationTasks` | list<[MacModificationTask](shapes-11.md#macmodificationtask)> |  | Information about the tasks. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeManagedPrefixLists`

- Describes your managed prefix lists and any Amazon Web Services-managed prefix lists.
- HTTP: `POST /` with `Action=DescribeManagedPrefixLists`
- CLI: `aws ec2 describe-managed-prefix-lists`
- boto3: `describe_managed_prefix_lists` (client `ec2`)
- IAM actions: `ec2:DescribeManagedPrefixLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PrefixLists`, pageSize `MaxResults`

Request (`DescribeManagedPrefixListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `owner-id` - The ID of the prefix list owner.<br>- `prefix-list-id` - The ID of the prefix list.<br>- `prefix-list-name` - The name of the prefix list. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `PrefixListIds` | list<string> | no |  | One or more prefix list IDs. |

Response (`DescribeManagedPrefixListsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `PrefixLists` | list<[ManagedPrefixList](shapes-11.md#managedprefixlist)> |  | Information about the prefix lists. |

### `DescribeMetricCategories`

- Describes the specified metric categories, or all of your metric categories.<br>For more information, see [Use metric categories for additional metrics](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html#detailed-monitoring-metric-categories) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribeMetricCategories`
- CLI: `aws ec2 describe-metric-categories`
- boto3: `describe_metric_categories` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MetricCategories`, pageSize `MaxResults`

Request (`DescribeMetricCategoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricCategoryIds` | list<string> | no |  | The IDs of the metric categories. If you specify IDs, you can't specify `MaxResults` or `NextToken`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `metric-name` - The name of a metric in the metric category. |
| `MaxResults` | integer | no | range 5..100 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination).<br>Valid range: 5 - 100. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeMetricCategoriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricCategories` | list<[MetricCategory](shapes-11.md#metriccategory)> |  | Information about the metric categories. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeMovingAddresses`

- Note:<br>This action is deprecated.<br>Describes your Elastic IP addresses that are being moved from or being restored to the EC2-Classic platform. This request does not return information about any other Elastic IP addresses in your account.
- HTTP: `POST /` with `Action=DescribeMovingAddresses`
- CLI: `aws ec2 describe-moving-addresses`
- boto3: `describe_moving_addresses` (client `ec2`)
- IAM actions: `ec2:DescribeMovingAddresses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MovingAddressStatuses`, pageSize `MaxResults`

Request (`DescribeMovingAddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PublicIps` | list<string> | no |  | One or more Elastic IP addresses. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `moving-status` - The status of the Elastic IP address (`MovingToVpc` \| `RestoringToClassic`). |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return for the request in a single page. The remaining results of the initial request can be seen by sending another request with the returned `NextToken` value. This value can be between 5 and 1000; if `MaxResults` is given a value outside of this range, an error is returned.<br>Default: If no value is provided, the default is 1000. |

Response (`DescribeMovingAddressesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MovingAddressStatuses` | list<[MovingAddressStatus](shapes-7.md#movingaddressstatus)> |  | The status for each Elastic IP address. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Example from the model (`smithy.api#examples` of `DescribeMovingAddresses`, lines 50456-50467 of the model file, verbatim): To describe your moving addresses

```json
          {
            "title": "To describe your moving addresses",
            "documentation": "This example describes all of your moving Elastic IP addresses.",
            "output": {
              "MovingAddressStatuses": [
                {
                  "PublicIp": "198.51.100.0",
                  "MoveStatus": "movingToVpc"
                }
              ]
            }
          }
```

### `DescribeNatGateways`

- Describes your NAT gateways. The default is to describe all your NAT gateways. Alternatively, you can specify specific NAT gateway IDs or filter the results to include only the NAT gateways that match specific criteria.
- HTTP: `POST /` with `Action=DescribeNatGateways`
- CLI: `aws ec2 describe-nat-gateways`
- boto3: `describe_nat_gateways` (client `ec2`)
- IAM actions: `ec2:DescribeNatGateways`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NatGateways`, pageSize `MaxResults`

Request (`DescribeNatGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filter` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `nat-gateway-id` - The ID of the NAT gateway.<br>- `state` - The state of the NAT gateway (`pending` \| `failed` \| `available` \| `deleting` \| `deleted`).<br>- `subnet-id` - The ID of the subnet in which the NAT gateway resides.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC in which the NAT gateway resides. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `NatGatewayIds` | list<string> | no |  | The IDs of the NAT gateways. |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`DescribeNatGatewaysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NatGateways` | list<[NatGateway](shapes-11.md#natgateway)> |  | Information about the NAT gateways. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeNatGateways`, lines 50569-50601 of the model file, verbatim): To describe a NAT gateway

```json
          {
            "title": "To describe a NAT gateway",
            "documentation": "This example describes the NAT gateway for the specified VPC.",
            "input": {
              "Filter": [
                {
                  "Name": "vpc-id",
                  "Values": [
                    "vpc-1a2b3c4d"
                  ]
                }
              ]
            },
            "output": {
              "NatGateways": [
                {
                  "NatGatewayAddresses": [
                    {
                      "PublicIp": "198.11.222.333",
                      "NetworkInterfaceId": "eni-9dec76cd",
                      "AllocationId": "eipalloc-89c620ec",
                      "PrivateIp": "10.0.0.149"
                    }
                  ],
                  "VpcId": "vpc-1a2b3c4d",
                  "State": "available",
                  "NatGatewayId": "nat-05dba92075d71c408",
                  "SubnetId": "subnet-847e4dc2",
                  "CreateTime": "2015-12-01T12:26:55.983Z"
                }
              ]
            }
          }
```

### `DescribeNetworkAcls`

- Describes your network ACLs. The default is to describe all your network ACLs. Alternatively, you can specify specific network ACL IDs or filter the results to include only the network ACLs that match specific criteria.<br>For more information, see [Network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DescribeNetworkAcls`
- CLI: `aws ec2 describe-network-acls`
- boto3: `describe_network_acls` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkAcls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkAcls`, pageSize `MaxResults`

Request (`DescribeNetworkAclsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkAclIds` | list<string> | no |  | The IDs of the network ACLs. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `association.association-id` - The ID of an association ID for the ACL.<br>- `association.network-acl-id` - The ID of the network ACL involved in the association.<br>- `association.subnet-id` - The ID of the subnet involved in the association.<br>- `default` - Indicates whether the ACL is the default network ACL for the VPC.<br>- `entry.cidr` - The IPv4 CIDR range specified in the entry.<br>- `entry.icmp.code` - The ICMP code specified in the entry, if any.<br>- `entry.icmp.type` - The ICMP type specified in the entry, if any.<br>- `entry.ipv6-cidr` - The IPv6 CIDR range specified in the entry.<br>- `entry.port-range.from` - The start of the port range specified in the entry.<br>- `entry.port-range.to` - The end of the port range specified in the entry.<br>- `entry.protocol` - The protocol specified in the entry (`tcp` \| `udp` \| `icmp` or a protocol number).<br>- `entry.rule-action` - Allows or denies the matching traffic (`allow` \| `deny`).<br>- `entry.egress` - A Boolean that indicates the type of rule. Specify `true` for egress rules, or `false` for ingress rules.<br>- `entry.rule-number` - The number of an entry (in other words, rule) in the set of ACL entries.<br>- `network-acl-id` - The ID of the network ACL.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the network ACL.<br>- `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC for the network ACL. |

Response (`DescribeNetworkAclsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkAcls` | list<[NetworkAcl](shapes-11.md#networkacl)> |  | Information about the network ACLs. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeNetworkAcls`, lines 50771-50812 of the model file, verbatim): To describe a network ACL

```json
          {
            "title": "To describe a network ACL",
            "documentation": "This example describes the specified network ACL.",
            "input": {
              "NetworkAclIds": [
                "acl-5fb85d36"
              ]
            },
            "output": {
              "NetworkAcls": [
                {
                  "Associations": [
                    {
                      "SubnetId": "subnet-65ea5f08",
                      "NetworkAclId": "acl-9aeb5ef7",
                      "NetworkAclAssociationId": "aclassoc-66ea5f0b"
                    }
                  ],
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
              ]
            }
          }
```

### `DescribeNetworkInsightsAccessScopeAnalyses`

- Describes the specified Network Access Scope analyses.
- HTTP: `POST /` with `Action=DescribeNetworkInsightsAccessScopeAnalyses`
- CLI: `aws ec2 describe-network-insights-access-scope-analyses`
- boto3: `describe_network_insights_access_scope_analyses` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkInsightsAccessScopeAnalyses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkInsightsAccessScopeAnalyses`, pageSize `MaxResults`

Request (`DescribeNetworkInsightsAccessScopeAnalysesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysisIds` | list<string> | no |  | The IDs of the Network Access Scope analyses. |
| `NetworkInsightsAccessScopeId` | string | no |  | The ID of the Network Access Scope. |
| `AnalysisStartTimeBegin` | timestamp | no |  | Filters the results based on the start time. The analysis must have started on or after this time. |
| `AnalysisStartTimeEnd` | timestamp | no |  | Filters the results based on the start time. The analysis must have started on or before this time. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | There are no supported filters. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeNetworkInsightsAccessScopeAnalysesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScopeAnalyses` | list<[NetworkInsightsAccessScopeAnalysis](shapes-11.md#networkinsightsaccessscopeanalysis)> |  | The Network Access Scope analyses. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeNetworkInsightsAccessScopes`

- Describes the specified Network Access Scopes.
- HTTP: `POST /` with `Action=DescribeNetworkInsightsAccessScopes`
- CLI: `aws ec2 describe-network-insights-access-scopes`
- boto3: `describe_network_insights_access_scopes` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkInsightsAccessScopes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkInsightsAccessScopes`, pageSize `MaxResults`

Request (`DescribeNetworkInsightsAccessScopesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeIds` | list<string> | no |  | The IDs of the Network Access Scopes. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | There are no supported filters. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeNetworkInsightsAccessScopesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScopes` | list<[NetworkInsightsAccessScope](shapes-11.md#networkinsightsaccessscope)> |  | The Network Access Scopes. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeNetworkInsightsAnalyses`

- Describes one or more of your network insights analyses.
- HTTP: `POST /` with `Action=DescribeNetworkInsightsAnalyses`
- CLI: `aws ec2 describe-network-insights-analyses`
- boto3: `describe_network_insights_analyses` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkInsightsAnalyses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkInsightsAnalyses`, pageSize `MaxResults`

Request (`DescribeNetworkInsightsAnalysesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAnalysisIds` | list<string> | no |  | The ID of the network insights analyses. You must specify either analysis IDs or a path ID. |
| `NetworkInsightsPathId` | string | no |  | The ID of the path. You must specify either a path ID or analysis IDs. |
| `AnalysisStartTime` | timestamp | no |  | The time when the network insights analyses started. |
| `AnalysisEndTime` | timestamp | no |  | The time when the network insights analyses ended. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- path-found - A Boolean value that indicates whether a feasible path is found.<br>- status - The status of the analysis (running \| succeeded \| failed). |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeNetworkInsightsAnalysesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAnalyses` | list<[NetworkInsightsAnalysis](shapes-13.md#networkinsightsanalysis)> |  | Information about the network insights analyses. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeNetworkInsightsPaths`

- Describes one or more of your paths.
- HTTP: `POST /` with `Action=DescribeNetworkInsightsPaths`
- CLI: `aws ec2 describe-network-insights-paths`
- boto3: `describe_network_insights_paths` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkInsightsPaths`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkInsightsPaths`, pageSize `MaxResults`

Request (`DescribeNetworkInsightsPathsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsPathIds` | list<string> | no |  | The IDs of the paths. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters. The following are the possible values:<br>- destination - The ID of the resource.<br>- filter-at-source.source-address - The source IPv4 address at the source.<br>- filter-at-source.source-port-range - The source port range at the source.<br>- filter-at-source.destination-address - The destination IPv4 address at the source.<br>- filter-at-source.destination-port-range - The destination port range at the source.<br>- filter-at-destination.source-address - The source IPv4 address at the destination.<br>- filter-at-destination.source-port-range - The source port range at the destination.<br>- filter-at-destination.destination-address - The destination IPv4 address at the destination.<br>- filter-at-destination.destination-port-range - The destination port range at the destination.<br>- protocol - The protocol.<br>- source - The ID of the resource. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NextToken` | string | no |  | The token for the next page of results. |

Response (`DescribeNetworkInsightsPathsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsPaths` | list<[NetworkInsightsPath](shapes-11.md#networkinsightspath)> |  | Information about the paths. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeNetworkInterfaceAttribute`

- Describes a network interface attribute. You can specify only one attribute at a time.
- HTTP: `POST /` with `Action=DescribeNetworkInterfaceAttribute`
- CLI: `aws ec2 describe-network-interface-attribute`
- boto3: `describe_network_interface_attribute` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkInterfaceAttribute`

Request (`DescribeNetworkInterfaceAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `Attribute` | [NetworkInterfaceAttribute](shapes-7.md#networkinterfaceattribute) | no |  | The attribute of the network interface. This parameter is required. |

Response (`DescribeNetworkInterfaceAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attachment` | [NetworkInterfaceAttachment](shapes-7.md#networkinterfaceattachment) |  | The attachment (if any) of the network interface. |
| `Description` | [AttributeValue](shapes-1.md#attributevalue) |  | The description of the network interface. |
| `Groups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> |  | The security groups associated with the network interface. |
| `NetworkInterfaceId` | string |  | The ID of the network interface. |
| `SourceDestCheck` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) |  | Indicates whether source/destination checking is enabled. |
| `AssociatePublicIpAddress` | boolean |  | Indicates whether to assign a public IPv4 address to a network interface. This option can be enabled for any network interface but will only apply to the primary network interface (eth0). |

Example from the model (`smithy.api#examples` of `DescribeNetworkInterfaceAttribute`, lines 51272-51291 of the model file, verbatim): To describe the attachment attribute of a network interface

```json
          {
            "title": "To describe the attachment attribute of a network interface",
            "documentation": "This example describes the attachment attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "Attribute": "attachment"
            },
            "output": {
              "NetworkInterfaceId": "eni-686ea200",
              "Attachment": {
                "Status": "attached",
                "DeviceIndex": 0,
                "AttachTime": "2015-05-21T20:02:20.000Z",
                "InstanceId": "i-1234567890abcdef0",
                "DeleteOnTermination": true,
                "AttachmentId": "eni-attach-43348162",
                "InstanceOwnerId": "123456789012"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeNetworkInterfaceAttribute`, lines 51292-51305 of the model file, verbatim): To describe the description attribute of a network interface

```json
          {
            "title": "To describe the description attribute of a network interface",
            "documentation": "This example describes the description attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "Attribute": "description"
            },
            "output": {
              "NetworkInterfaceId": "eni-686ea200",
              "Description": {
                "Value": "My description"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeNetworkInterfaceAttribute`, lines 51306-51322 of the model file, verbatim): To describe the groupSet attribute of a network interface

```json
          {
            "title": "To describe the groupSet attribute of a network interface",
            "documentation": "This example describes the groupSet attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "Attribute": "groupSet"
            },
            "output": {
              "NetworkInterfaceId": "eni-686ea200",
              "Groups": [
                {
                  "GroupName": "my-security-group",
                  "GroupId": "sg-903004f8"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeNetworkInterfaceAttribute`, lines 51323-51336 of the model file, verbatim): To describe the sourceDestCheck attribute of a network interface

```json
          {
            "title": "To describe the sourceDestCheck attribute of a network interface",
            "documentation": "This example describes the sourceDestCheck attribute of the specified network interface.",
            "input": {
              "NetworkInterfaceId": "eni-686ea200",
              "Attribute": "sourceDestCheck"
            },
            "output": {
              "NetworkInterfaceId": "eni-686ea200",
              "SourceDestCheck": {
                "Value": true
              }
            }
          }
```

### `DescribeNetworkInterfacePermissions`

- Describes the permissions for your network interfaces.
- HTTP: `POST /` with `Action=DescribeNetworkInterfacePermissions`
- CLI: `aws ec2 describe-network-interface-permissions`
- boto3: `describe_network_interface_permissions` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkInterfacePermissions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkInterfacePermissions`, pageSize `MaxResults`

Request (`DescribeNetworkInterfacePermissionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfacePermissionIds` | list<string> | no |  | The network interface permission IDs. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `network-interface-permission.network-interface-permission-id` - The ID of the permission.<br>- `network-interface-permission.network-interface-id` - The ID of the network interface.<br>- `network-interface-permission.aws-account-id` - The Amazon Web Services account ID.<br>- `network-interface-permission.aws-service` - The Amazon Web Services service.<br>- `network-interface-permission.permission` - The type of permission (`INSTANCE-ATTACH` \| `EIP-ASSOCIATE`). |
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..255 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. If this parameter is not specified, up to 50 results are returned by default. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |

Response (`DescribeNetworkInterfacePermissionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInterfacePermissions` | list<[NetworkInterfacePermission](shapes-7.md#networkinterfacepermission)> |  | The network interface permissions. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

### `DescribeNetworkInterfaces`

- Describes the specified network interfaces or all your network interfaces.<br>If you have a large number of network interfaces, the operation fails unless you use pagination or one of the following filters: `attachment.instance-id`, `group-id`, `mac-address`, `private-dns-name`, `private-ip-address`, `subnet-id`, or `vpc-id`.<br>Important:<br>We strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and timeouts.
- HTTP: `POST /` with `Action=DescribeNetworkInterfaces`
- CLI: `aws ec2 describe-network-interfaces`
- boto3: `describe_network_interfaces` (client `ec2`)
- IAM actions: `ec2:DescribeNetworkInterfaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkInterfaces`, pageSize `MaxResults`

Request (`DescribeNetworkInterfacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. You cannot specify this parameter and the network interface IDs parameter in the same request. For more information, see [Pagination](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination). |
| `IncludeManagedResources` | boolean | no |  | Indicates whether to include managed resources in the output. If this parameter is set to `true`, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceIds` | list<string> | no |  | The network interface IDs.<br>Default: Describes all your network interfaces. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `association.allocation-id` - The allocation ID returned when you allocated the Elastic IP address (IPv4) for your network interface.<br>- `association.association-id` - The association ID returned when the network interface was associated with an IPv4 address.<br>- `addresses.association.owner-id` - The owner ID of the addresses associated with the network interface.<br>- `addresses.association.public-ip` - The association ID returned when the network interface was associated with the Elastic IP address (IPv4).<br>- `addresses.primary` - Whether the private IPv4 address is the primary IP address associated with the network interface.<br>- `addresses.private-ip-address` - The private IPv4 addresses associated with the network interface.<br>- `association.ip-owner-id` - The owner of the Elastic IP address (IPv4) associated with the network interface.<br>- `association.public-ip` - The address of the Elastic IP address (IPv4) bound to the network interface.<br>- `association.public-dns-name` - The public DNS name for the network interface (IPv4).<br>- `attachment.attach-time` - The time that the network interface was attached to an instance.<br>- `attachment.attachment-id` - The ID of the interface attachment.<br>- `attachment.delete-on-termination` - Indicates whether the attachment is deleted when an instance is terminated.<br>- `attachment.device-index` - The device index to which the network interface is attached.<br>- `attachment.instance-id` - The ID of the instance to which the network interface is attached.<br>- `attachment.instance-owner-id` - The owner ID of the instance to which the network interface is attached.<br>- `attachment.status` - The status of the attachment (`attaching` \| `attached` \| `detaching` \| `detached`).<br>- `availability-zone` - The Availability Zone of the network interface.<br>- `availability-zone-id` - The ID of the Availability Zone of the network interface.<br>- `description` - The description of the network interface.<br>- `group-id` - The ID of a security group associated with the network interface.<br>- `ipv6-addresses.ipv6-address` - An IPv6 address associated with the network interface.<br>- `interface-type` - The type of network interface (`api_gateway_managed` \| `aws_codestar_connections_managed` \| `branch` \| `ec2_instance_connect_endpoint` \| `efa` \| `efa-only` \| `efs` \| `evs` \| `gateway_load_balancer` \| `gateway_load_balancer_endpoint` \| `global_accelerator_managed` \| `interface` \| `iot_rules_managed` \| `lambda` \| `load_balancer` \| `nat_gateway` \| `network_load_balancer` \| `quicksight` \| `transit_gateway` \| `trunk` \| `vpc_endpoint`).<br>- `mac-address` - The MAC address of the network interface.<br>- `network-interface-id` - The ID of the network interface.<br>- `operator.managed` - A Boolean that indicates whether this is a managed network interface.<br>- `operator.principal` - The principal that manages the network interface. Only valid for managed network interfaces, where `managed` is `true`.<br>- `owner-id` - The Amazon Web Services account ID of the network interface owner.<br>- `private-dns-name` - The private DNS name of the network interface (IPv4).<br>- `private-ip-address` - The private IPv4 address or addresses of the network interface.<br>- `requester-id` - The alias or Amazon Web Services account ID of the principal or service that created the network interface.<br>- `requester-managed` - Indicates whether the network interface is being managed by an Amazon Web Services service (for example, Amazon Web Services Management Console, Auto Scaling, and so on).<br>- `source-dest-check` - Indicates whether the network interface performs source/destination checking. A value of `true` means checking is enabled, and `false` means checking is disabled. The value must be `false` for the network interface to perform network address translation (NAT) in your VPC.<br>- `status` - The status of the network interface. If the network interface is not attached to an instance, the status is `available`; if a network interface is attached to an instance the status is `in-use`.<br>- `subnet-id` - The ID of the subnet for the network interface.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.<br>- `vpc-id` - The ID of the VPC for the network interface. |

Response (`DescribeNetworkInterfacesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInterfaces` | list<[NetworkInterface](shapes-11.md#networkinterface)> |  | Information about the network interfaces. |
| `NextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Example from the model (`smithy.api#examples` of `DescribeNetworkInterfaces`, lines 51530-51591 of the model file, verbatim): To describe a network interface

```json
          {
            "title": "To describe a network interface",
            "documentation": "",
            "input": {
              "NetworkInterfaceIds": [
                "eni-e5aa89a3"
              ]
            },
            "output": {
              "NetworkInterfaces": [
                {
                  "Status": "in-use",
                  "MacAddress": "02:2f:8f:b0:cf:75",
                  "SourceDestCheck": true,
                  "VpcId": "vpc-a01106c2",
                  "Description": "my network interface",
                  "Association": {
                    "PublicIp": "203.0.113.12",
                    "AssociationId": "eipassoc-0fbb766a",
                    "PublicDnsName": "ec2-203-0-113-12.compute-1.amazonaws.com",
                    "IpOwnerId": "123456789012"
                  },
                  "NetworkInterfaceId": "eni-e5aa89a3",
                  "PrivateIpAddresses": [
                    {
                      "PrivateDnsName": "ip-10-0-1-17.ec2.internal",
                      "Association": {
                        "PublicIp": "203.0.113.12",
                        "AssociationId": "eipassoc-0fbb766a",
                        "PublicDnsName": "ec2-203-0-113-12.compute-1.amazonaws.com",
                        "IpOwnerId": "123456789012"
                      },
                      "Primary": true,
                      "PrivateIpAddress": "10.0.1.17"
                    }
                  ],
                  "RequesterManaged": false,
                  "PrivateDnsName": "ip-10-0-1-17.ec2.internal",
                  "AvailabilityZone": "us-east-1d",
                  "Attachment": {
                    "Status": "attached",
                    "DeviceIndex": 1,
                    "AttachTime": "2013-11-30T23:36:42.000Z",
                    "InstanceId": "i-1234567890abcdef0",
                    "DeleteOnTermination": false,
                    "AttachmentId": "eni-attach-66c4350a",
                    "InstanceOwnerId": "123456789012"
                  },
                  "Groups": [
                    {
                      "GroupName": "default",
                      "GroupId": "sg-8637d3e3"
                    }
                  ],
                  "SubnetId": "subnet-b61f49f0",
                  "OwnerId": "123456789012",
                  "TagSet": [],
                  "PrivateIpAddress": "10.0.1.17"
                }
              ]
            }
          }
```

### `DescribeNetworkingFlexCostAllocationPolicies`

- Describes one or more of your flex cost allocation policies. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=DescribeNetworkingFlexCostAllocationPolicies`
- CLI: `aws ec2 describe-networking-flex-cost-allocation-policies`
- boto3: `describe_networking_flex_cost_allocation_policies` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FlexCostAllocationPolicies`, pageSize `MaxResults`

Request (`DescribeNetworkingFlexCostAllocationPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyIds` | list<string> | no | length 1..1000 | The IDs of the flex cost allocation policies to describe. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return in a single call. The range is 5 to 1000. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>Default: 100 |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `fca-policy-id` - The ID of the policy.<br>- `managed-by` - The entity that manages the policy (`account` \| `declarative-policy`).<br>- `network-resource-type` - The type of network resource that the policy applies to (`natgw` \| `ec2` \| `pcx`).<br>- `showback-enabled` - Indicates whether showback reporting is enabled for the policy (`true` \| `false`). |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeNetworkingFlexCostAllocationPoliciesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlexCostAllocationPolicies` | list<[FlexCostAllocationPolicyDescription](shapes-11.md#flexcostallocationpolicydescription)> |  | Information about the flex cost allocation policies. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeNetworkingFlexCostAllocationPolicyAssociations`

- Describes the associations between your flex cost allocation policies and network resources. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `Action=DescribeNetworkingFlexCostAllocationPolicyAssociations`
- CLI: `aws ec2 describe-networking-flex-cost-allocation-policy-associations`
- boto3: `describe_networking_flex_cost_allocation_policy_associations` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FcaPolicyAssociations`, pageSize `MaxResults`

Request (`DescribeNetworkingFlexCostAllocationPolicyAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyAssociationIds` | list<string> | no | length 1..1000 | The IDs of the policy associations to describe. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return in a single call. The range is 5 to 1000. To retrieve the remaining results, make another call with the returned `nextToken` value.<br>Default: 100 |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `fca-policy-id` - The ID of the policy.<br>- `managed-by` - The entity that manages the association (`account` \| `declarative-policy`).<br>- `resource-id` - The ID of the associated network resource. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeNetworkingFlexCostAllocationPolicyAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FcaPolicyAssociations` | list<[FlexCostAllocationPolicyAssociationDescription](shapes-7.md#flexcostallocationpolicyassociationdescription)> |  | Information about the policy associations. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribeOutpostLags`

- Describes the Outposts link aggregation groups (LAGs).<br>Note:<br>LAGs are only available for second-generation Outposts racks at this time.
- HTTP: `POST /` with `Action=DescribeOutpostLags`
- CLI: `aws ec2 describe-outpost-lags`
- boto3: `describe_outpost_lags` (client `ec2`)
- IAM actions: `ec2:DescribeOutpostLags`

Request (`DescribeOutpostLagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutpostLagIds` | list<string> | no |  | The IDs of the Outpost LAGs. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters to use for narrowing down the request. The following filters are supported:<br>- `service-link-virtual-interface-id` - The ID of the service link virtual interface.<br>- `service-link-virtual-interface-arn` - The ARN of the service link virtual interface.<br>- `outpost-id` - The Outpost ID.<br>- `outpost-arn` - The Outpost ARN.<br>- `owner-id` - The ID of the Amazon Web Services account that owns the service link virtual interface.<br>- `vlan` - The ID of the address pool.<br>- `local-address` - The local address.<br>- `peer-address` - The peer address.<br>- `peer-bgp-asn` - The peer BGP ASN.<br>- `outpost-lag-id` - The Outpost LAG ID.<br>- `configuration-state` - The configuration state of the service link virtual interface. |
| `MaxResults` | integer | no | range 5..1000 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DescribeOutpostLagsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutpostLags` | list<[OutpostLag](shapes-11.md#outpostlag)> |  | The Outpost LAGs. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `DescribePlacementGroups`

- Describes the specified placement groups or all of your placement groups.<br>Note:<br>To describe a specific placement group that is shared with your account, you must specify the ID of the placement group using the `GroupId` parameter. Specifying the name of a shared placement group using the `GroupNames` parameter will result in an error.<br>For more information, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DescribePlacementGroups`
- CLI: `aws ec2 describe-placement-groups`
- boto3: `describe_placement_groups` (client `ec2`)
- IAM actions: `ec2:DescribePlacementGroups`

Request (`DescribePlacementGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupIds` | list<string> | no |  | The IDs of the placement groups. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupNames` | list<string> | no |  | The names of the placement groups.<br>Constraints:<br>- You can specify a name only if the placement group is owned by your account.<br>- If a placement group is shared with your account, specifying the name results in an error. You must use the `GroupId` parameter instead. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | The filters.<br>- `group-name` - The name of the placement group.<br>- `group-arn` - The Amazon Resource Name (ARN) of the placement group.<br>- `spread-level` - The spread level for the placement group (`host` \| `rack`).<br>- `state` - The state of the placement group (`pending` \| `available` \| `deleting` \| `deleted`).<br>- `strategy` - The strategy of the placement group (`cluster` \| `spread` \| `partition` \| `precision-time`).<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources that have a tag with a specific key, regardless of the tag value. |

Response (`DescribePlacementGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlacementGroups` | list<[PlacementGroup](shapes-11.md#placementgroup)> |  | Information about the placement groups. |

### `DescribePrefixLists`

- Describes available Amazon Web Services services in a prefix list format, which includes the prefix list name and prefix list ID of the service and the IP address range for the service.
- HTTP: `POST /` with `Action=DescribePrefixLists`
- CLI: `aws ec2 describe-prefix-lists`
- boto3: `describe_prefix_lists` (client `ec2`)
- IAM actions: `ec2:DescribePrefixLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PrefixLists`, pageSize `MaxResults`

Request (`DescribePrefixListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `prefix-list-id`: The ID of a prefix list.<br>- `prefix-list-name`: The name of a prefix list. |
| `MaxResults` | integer | no |  | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `PrefixListIds` | list<string> | no |  | One or more prefix list IDs. |

Response (`DescribePrefixListsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `PrefixLists` | list<[PrefixList](shapes-8.md#prefixlist)> |  | All available prefix lists. |

### `DescribePrincipalIdFormat`

- Describes the ID format settings for the root user and all IAM roles and IAM users that have explicitly specified a longer ID (17-character ID) preference.<br>By default, all IAM roles and IAM users default to the same ID settings as the root user, unless they explicitly override the settings. This request is useful for identifying those IAM users and IAM roles that have overridden the default ID settings.<br>The following resource types support longer IDs: `bundle` | `conversion-task` | `customer-gateway` | `dhcp-options` | `elastic-ip-allocation` | `elastic-ip-association` | `export-task` | `flow-log` | `image` | `import-task` | `instance` | `internet-gateway` | `network-acl` | `network-acl-association` | `network-interface` | `network-interface-attachment` | `prefix-list` | `reservation` | `route-table` | `route-table-association` | `security-group` | `snapshot` | `subnet` | `subnet-cidr-block-association` | `volume` | `vpc` | `vpc-cidr-block-association` | `vpc-endpoint` | `vpc-peering-connection` | `vpn-connection` | `vpn-gateway`.
- HTTP: `POST /` with `Action=DescribePrincipalIdFormat`
- CLI: `aws ec2 describe-principal-id-format`
- boto3: `describe_principal_id_format` (client `ec2`)
- IAM actions: `ec2:DescribePrincipalIdFormat`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Principals`, pageSize `MaxResults`

Request (`DescribePrincipalIdFormatRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Resources` | list<string> | no |  | The type of resource: `bundle` \| `conversion-task` \| `customer-gateway` \| `dhcp-options` \| `elastic-ip-allocation` \| `elastic-ip-association` \| `export-task` \| `flow-log` \| `image` \| `import-task` \| `instance` \| `internet-gateway` \| `network-acl` \| `network-acl-association` \| `network-interface` \| `network-interface-attachment` \| `prefix-list` \| `reservation` \| `route-table` \| `route-table-association` \| `security-group` \| `snapshot` \| `subnet` \| `subnet-cidr-block-association` \| `volume` \| `vpc` \| `vpc-cidr-block-association` \| `vpc-endpoint` \| `vpc-peering-connection` \| `vpn-connection` \| `vpn-gateway` |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned NextToken value. |
| `NextToken` | string | no |  | The token to request the next page of results. |

Response (`DescribePrincipalIdFormatResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Principals` | list<[PrincipalIdFormat](shapes-8.md#principalidformat)> |  | Information about the ID format settings for the ARN. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

### `DescribePublicIpv4Pools`

- Describes the specified IPv4 address pools.
- HTTP: `POST /` with `Action=DescribePublicIpv4Pools`
- CLI: `aws ec2 describe-public-ipv4-pools`
- boto3: `describe_public_ipv4_pools` (client `ec2`)
- IAM actions: `ec2:DescribePublicIpv4Pools`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PublicIpv4Pools`, pageSize `MaxResults`

Request (`DescribePublicIpv4PoolsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolIds` | list<string> | no |  | The IDs of the address pools. |
| `NextToken` | string | no |  | The token for the next page of results. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters.<br>- `tag`:\<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>- `tag-key` - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |

Response (`DescribePublicIpv4PoolsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PublicIpv4Pools` | list<[PublicIpv4Pool](shapes-11.md#publicipv4pool)> |  | Information about the address pools. |
| `NextToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `DescribeMovingAddresses` says "This action is deprecated.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `DescribeMovingAddresses`: `ec2:DescribeMovingAddresses` (linked to https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeMovingAddresses.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
