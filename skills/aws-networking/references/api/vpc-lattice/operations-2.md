---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json
---

# Amazon VPC Lattice operations (vpc-lattice) (part 2/2)

## Signature / Usage

Operations of `vpc-lattice` (sdkId `VPC Lattice`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListServiceNetworkResourceAssociations`, built from the `smithy.api#http` trait; no values or body.

```http
GET /servicenetworkresourceassociations HTTP/1.1
```

## Options / Props

### `ListServiceNetworkResourceAssociations`

- Lists the associations between a service network and a resource configuration.
- HTTP: `GET /servicenetworkresourceassociations` (success 200)
- CLI: `aws vpc-lattice list-service-network-resource-associations`
- boto3: `list_service_network_resource_associations` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListServiceNetworkResourceAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListServiceNetworkResourceAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkIdentifier` | string | query `serviceNetworkIdentifier` | no | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID of the service network. |
| `resourceConfigurationIdentifier` | string | query `resourceConfigurationIdentifier` | no | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ID of the resource configuration. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum page size. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | If there are additional results, a pagination token for the next page of results. |
| `includeChildren` | boolean | query `includeChildren` | no |  | Include service network resource associations of the child resource configuration with the grouped resource configuration.<br>The type is boolean and the default value is false. |

Response (`ListServiceNetworkResourceAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ServiceNetworkResourceAssociationSummary](shapes-1.md#servicenetworkresourceassociationsummary)> | body |  | Information about the associations. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceNetworkServiceAssociations`

- Lists the associations between a service network and a service. You can filter the list either by service or service network. You must provide either the service network identifier or the service identifier.<br>Every association in Amazon VPC Lattice has a unique Amazon Resource Name (ARN), such as when a service network is associated with a VPC or when a service is associated with a service network. If the association is for a resource is shared with another account, the association includes the local account ID as the prefix in the ARN.
- HTTP: `GET /servicenetworkserviceassociations` (success 200)
- CLI: `aws vpc-lattice list-service-network-service-associations`
- boto3: `list_service_network_service_associations` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListServiceNetworkServiceAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListServiceNetworkServiceAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkIdentifier` | string | query `serviceNetworkIdentifier` | no | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID or ARN of the service network. |
| `serviceIdentifier` | string | query `serviceIdentifier` | no | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListServiceNetworkServiceAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ServiceNetworkServiceAssociationSummary](shapes-1.md#servicenetworkserviceassociationsummary)> | body |  | Information about the associations. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceNetworkVpcAssociations`

- Lists the associations between a service network and a VPC. You can filter the list either by VPC or service network. You must provide either the ID of the service network identifier or the ID of the VPC.
- HTTP: `GET /servicenetworkvpcassociations` (success 200)
- CLI: `aws vpc-lattice list-service-network-vpc-associations`
- boto3: `list_service_network_vpc_associations` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListServiceNetworkVpcAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListServiceNetworkVpcAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkIdentifier` | string | query `serviceNetworkIdentifier` | no | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID or ARN of the service network. |
| `vpcIdentifier` | string | query `vpcIdentifier` | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID or ARN of the VPC. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListServiceNetworkVpcAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ServiceNetworkVpcAssociationSummary](shapes-1.md#servicenetworkvpcassociationsummary)> | body |  | Information about the associations. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceNetworkVpcEndpointAssociations`

- Lists the associations between a service network and a VPC endpoint.
- HTTP: `GET /servicenetworkvpcendpointassociations` (success 200)
- CLI: `aws vpc-lattice list-service-network-vpc-endpoint-associations`
- boto3: `list_service_network_vpc_endpoint_associations` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListServiceNetworkVpcEndpointAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListServiceNetworkVpcEndpointAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkIdentifier` | string | query `serviceNetworkIdentifier` | yes | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID of the service network associated with the VPC endpoint. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum page size. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Response (`ListServiceNetworkVpcEndpointAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ServiceNetworkEndpointAssociation](shapes-1.md#servicenetworkendpointassociation)> | body |  | Information about the association between the VPC endpoint and service network. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceNetworks`

- Lists the service networks owned by or shared with this account. The account ID in the ARN shows which account owns the service network.
- HTTP: `GET /servicenetworks` (success 200)
- CLI: `aws vpc-lattice list-service-networks`
- boto3: `list_service_networks` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListServiceNetworks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListServiceNetworksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListServiceNetworksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ServiceNetworkSummary](shapes-1.md#servicenetworksummary)> | body |  | Information about the service networks. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServices`

- Lists the services owned by the caller account or shared with the caller account.
- HTTP: `GET /services` (success 200)
- CLI: `aws vpc-lattice list-services`
- boto3: `list_services` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListServicesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListServicesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ServiceSummary](shapes-1.md#servicesummary)> | body |  | Information about the services. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for the specified resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws vpc-lattice list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..1224; pattern `^arn:[a-z0-9][-.a-z0-9]{0,62}:vpc-lattice:([a-z0-9][-.a-z0-9]{0,62})?:\d{12}?:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length ..200 | Information about the tags. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTargetGroups`

- Lists your target groups. You can narrow your search by using the filters below in your request.
- HTTP: `GET /targetgroups` (success 200)
- CLI: `aws vpc-lattice list-target-groups`
- boto3: `list_target_groups` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListTargetGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListTargetGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |
| `vpcIdentifier` | string | query `vpcIdentifier` | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID or ARN of the VPC. |
| `targetGroupType` | string | query `targetGroupType` | no |  | The target group type. |

Response (`ListTargetGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[TargetGroupSummary](shapes-1.md#targetgroupsummary)> | body |  | Information about the target groups. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTargets`

- Lists the targets for the target group. By default, all targets are included. You can use this API to check the health status of targets. You can also ﬁlter the results by target.
- HTTP: `POST /targetgroups/{targetGroupIdentifier}/listtargets` (success 200)
- CLI: `aws vpc-lattice list-targets`
- boto3: `list_targets` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListTargets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetGroupIdentifier` | string | uri | yes | length 17..2048; pattern `^((tg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}))$` | The ID or ARN of the target group. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |
| `targets` | list<[Target](shapes-1.md#target)> | body | no | length 0..20 | The targets. |

Response (`ListTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[TargetSummary](shapes-1.md#targetsummary)> | body |  | Information about the targets. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAuthPolicy`

- Creates or updates the auth policy. The policy string in JSON must not contain newlines or blank lines.<br>For more information, see [Auth policies](https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.html) in the Amazon VPC Lattice User Guide.
- HTTP: `PUT /authpolicy/{resourceIdentifier}` (success 200)
- CLI: `aws vpc-lattice put-auth-policy`
- boto3: `put_auth_policy` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:PutAuthPolicy`

Request (`PutAuthPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | uri | yes | length 17..200; pattern `^((((sn)\|(svc)\|(rcfg))-[0-9a-z]{17})\|(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(resourceconfiguration/rcfg)\|(service/svc))-[0-9a-z]{17}))$` | The ID or ARN of the service network or service for which the policy is created. |
| `policy` | string | body | yes | length ..102400 | The auth policy. The policy string in JSON must not contain newlines or blank lines. |

Response (`PutAuthPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length ..102400 | The auth policy. The policy string in JSON must not contain newlines or blank lines. |
| `state` | string | body |  | The state of the auth policy. The auth policy is only active when the auth type is set to `AWS_IAM`. If you provide a policy, then authentication and authorization decisions are made based on this policy and the client's IAM policy. If the Auth type is `NONE`, then, any auth policy that you provide remains inactive. For more information, see [Create a service network](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-networks.html#create-service-network) in the Amazon VPC Lattice User Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Attaches a resource-based permission policy to a service or service network. The policy must contain the same actions and condition statements as the Amazon Web Services Resource Access Manager permission for sharing services and service networks.
- HTTP: `PUT /resourcepolicy/{resourceArn}` (success 200)
- CLI: `aws vpc-lattice put-resource-policy`
- boto3: `put_resource_policy` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..200; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(service/svc)\|(resourceconfiguration/rcfg))-[0-9a-z]{17}$` | The ID or ARN of the service network or service for which the policy is created. |
| `policy` | string | body | yes | length 1..10000; pattern `^.*\S.*$` | An IAM policy. The policy string in JSON must not contain newlines or blank lines. |

Response (`PutResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterTargets`

- Registers the targets with the target group. If it's a Lambda target, you can only have one target in a target group.
- HTTP: `POST /targetgroups/{targetGroupIdentifier}/registertargets` (success 200)
- CLI: `aws vpc-lattice register-targets`
- boto3: `register_targets` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:RegisterTargets`

Request (`RegisterTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetGroupIdentifier` | string | uri | yes | length 17..2048; pattern `^((tg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}))$` | The ID or ARN of the target group. |
| `targets` | list<[Target](shapes-1.md#target)> | body | yes | length 1..100 | The targets. |

Response (`RegisterTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successful` | list<[Target](shapes-1.md#target)> | body |  | The targets that were successfully registered. |
| `unsuccessful` | list<[TargetFailure](shapes-1.md#targetfailure)> | body |  | The targets that were not registered. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartDomainVerification`

- Starts the domain verification process for a custom domain name.
- HTTP: `POST /domainverifications` (success 201)
- CLI: `aws vpc-lattice start-domain-verification`
- boto3: `start_domain_verification` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:StartDomainVerification`, `vpc-lattice:TagResource`
- Idempotent

Request (`StartDomainVerificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `domainName` | string | body | yes | length 3..255 | The domain name to verify ownership for. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the domain verification. |

Response (`StartDomainVerificationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^dv-[a-fA-F0-9]{17}$` | The ID of the domain verification. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}$` | The Amazon Resource Name (ARN) of the domain verification. |
| `domainName` | string | body | length 3..255 | The domain name being verified. |
| `status` | string | body |  | The current status of the domain verification process. |
| `txtMethodConfig` | [TxtMethodConfig](shapes-1.md#txtmethodconfig) | body |  | The TXT record configuration used for domain verification. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds the specified tags to the specified resource.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws vpc-lattice tag-resource`
- boto3: `tag_resource` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..1224; pattern `^arn:[a-z0-9][-.a-z0-9]{0,62}:vpc-lattice:([a-z0-9][-.a-z0-9]{0,62})?:\d{12}?:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes | length ..200 | The tags for the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws vpc-lattice untag-resource`
- boto3: `untag_resource` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..1224; pattern `^arn:[a-z0-9][-.a-z0-9]{0,62}:vpc-lattice:([a-z0-9][-.a-z0-9]{0,62})?:\d{12}?:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length ..200 | The tag keys of the tags to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccessLogSubscription`

- Updates the specified access log subscription.
- HTTP: `PATCH /accesslogsubscriptions/{accessLogSubscriptionIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-access-log-subscription`
- boto3: `update_access_log_subscription` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateAccessLogSubscription`
- Idempotent

Request (`UpdateAccessLogSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessLogSubscriptionIdentifier` | string | uri | yes | length 17..2048; pattern `^((als-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:accesslogsubscription/als-[0-9a-z]{17}))$` | The ID or ARN of the access log subscription. |
| `destinationArn` | string | body | yes | length 20..2048; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:([^/].*)?$` | The Amazon Resource Name (ARN) of the access log destination. |

Response (`UpdateAccessLogSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^als-[0-9a-z]{17}$` | The ID of the access log subscription. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:accesslogsubscription/als-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the access log subscription. |
| `resourceId` | string | body | length 20..50; pattern `^((sn)\|(svc))-[0-9a-z]{17}$` | The ID of the resource. |
| `resourceArn` | string | body | length 20..200; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(service/svc)\|(resourceconfiguration/rcfg))-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the access log subscription. |
| `destinationArn` | string | body | length 20..2048; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:([^/].*)?$` | The Amazon Resource Name (ARN) of the access log destination. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateListener`

- Updates the specified listener for the specified service.
- HTTP: `PATCH /services/{serviceIdentifier}/listeners/{listenerIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-listener`
- boto3: `update_listener` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateListener`
- Idempotent

Request (`UpdateListenerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |
| `defaultAction` | [RuleAction](shapes-1.md#ruleaction) | body | yes |  | The action for the default rule. |

Response (`UpdateListenerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the listener. |
| `id` | string | body | length 26..26; pattern `^listener-[0-9a-z]{17}$` | The ID of the listener. |
| `name` | string | body | length 3..63; pattern `^(?!listener-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. |
| `protocol` | string | body |  | The protocol of the listener. |
| `port` | integer | body | range 1..65535 | The listener port. |
| `serviceArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `serviceId` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `defaultAction` | [RuleAction](shapes-1.md#ruleaction) | body |  | The action for the default rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateResourceConfiguration`

- Updates the specified resource configuration.
- HTTP: `PATCH /resourceconfigurations/{resourceConfigurationIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-resource-configuration`
- boto3: `update_resource_configuration` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateResourceConfiguration`

Request (`UpdateResourceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceConfigurationIdentifier` | string | uri | yes | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ID of the resource configuration. |
| `resourceConfigurationDefinition` | [ResourceConfigurationDefinition](shapes-1.md#resourceconfigurationdefinition) | body | no |  | Identifies the resource configuration in one of the following ways:<br>- Amazon Resource Name (ARN) - Supported resource-types that are provisioned by Amazon Web Services services, such as RDS databases, can be identified by their ARN.<br>- Domain name - Any domain name that is publicly resolvable.<br>- IP address - For IPv4 and IPv6, only IP addresses in the VPC are supported. |
| `allowAssociationToShareableServiceNetwork` | boolean | body | no |  | Indicates whether to add the resource configuration to service networks that are shared with other accounts. |
| `portRanges` | list<string> | body | no |  | The TCP port ranges that a consumer can use to access a resource configuration. You can separate port ranges with a comma. Example: 1-65535 or 1,2,22-30 |

Response (`UpdateResourceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration. |
| `name` | string | body | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource configuration. |
| `resourceGatewayId` | string | body | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway associated with the resource configuration. |
| `resourceConfigurationGroupId` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the group resource configuration. |
| `type` | [ResourceConfigurationType](shapes-1.md#resourceconfigurationtype) | body |  | The type of resource configuration.<br>- `SINGLE` - A single resource.<br>- `GROUP` - A group of resources.<br>- `CHILD` - A single resource that is part of a group resource configuration.<br>- `ARN` - An Amazon Web Services resource.<br>- `CIDR` - A network segment (a range of IP addresses) accessed through a `Tunnel` VPC endpoint. |
| `portRanges` | list<string> | body |  | The TCP port ranges that a consumer can use to access a resource configuration. You can separate port ranges with a comma. Example: 1-65535 or 1,2,22-30 |
| `allowAssociationToShareableServiceNetwork` | boolean | body |  | Indicates whether to add the resource configuration to service networks that are shared with other accounts. |
| `protocol` | [ProtocolType](shapes-1.md#protocoltype) | body |  | The TCP protocol accepted by the specified resource configuration. |
| `status` | string | body |  | The status of the resource configuration. |
| `resourceConfigurationDefinition` | [ResourceConfigurationDefinition](shapes-1.md#resourceconfigurationdefinition) | body |  | The resource configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateResourceGateway`

- Updates the specified resource gateway.
- HTTP: `PATCH /resourcegateways/{resourceGatewayIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-resource-gateway`
- boto3: `update_resource_gateway` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateResourceGateway`

Request (`UpdateResourceGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceGatewayIdentifier` | string | uri | yes | length 17..2048; pattern `^((rgw-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}))$` | The ID or ARN of the resource gateway. |
| `securityGroupIds` | list<string> | body | no | length 0..5 | The IDs of the security groups associated with the resource gateway. |
| `resourceConfigDnsResolution` | string | body | no |  | Indicates how DNS is resolved for resource configurations associated with this resource gateway.<br>- `IN_VPC` - DNS resolution occurs privately within the resource gateway's VPC. Use this when your resource domain names are hosted in private Route 53 hosted zones or on-premises DNS servers reachable from the VPC.<br>- `PUBLIC` - DNS resolution occurs against public DNS resolvers. Use this when your resource domain names are publicly resolvable. |

Response (`UpdateResourceGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..40; pattern `^(?!rgw-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource gateway. |
| `id` | string | body | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource gateway. |
| `status` | string | body |  | The status of the resource gateway. |
| `vpcId` | string | body | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC for the resource gateway. |
| `subnetIds` | list<string> | body |  | The IDs of the VPC subnets for the resource gateway. |
| `securityGroupIds` | list<string> | body |  | The IDs of the security groups associated with the resource gateway. |
| `ipAddressType` | string | body |  | The type of IP address used by the resource gateway. |
| `resourceConfigDnsResolution` | string | body |  | The DNS resolution type for resource configurations that are associated with this resource gateway. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRule`

- Updates a specified rule for the listener. You can't modify a default listener rule. To modify a default listener rule, use `UpdateListener`.
- HTTP: `PATCH /services/{serviceIdentifier}/listeners/{listenerIdentifier}/rules/{ruleIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-rule`
- boto3: `update_rule` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateRule`
- Idempotent

Request (`UpdateRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |
| `ruleIdentifier` | string | uri | yes | length 20..2048; pattern `^((rule-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$))$` | The ID or ARN of the rule. |
| `match` | [RuleMatch](shapes-1.md#rulematch) | body | no |  | The rule match. |
| `priority` | integer | body | no | range 1..2000 | The rule priority. A listener can't have multiple rules with the same priority. |
| `action` | [RuleAction](shapes-1.md#ruleaction) | body | no |  | Information about the action for the specified listener rule. |

Response (`UpdateRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the listener. |
| `id` | string | body | length 5..22; pattern `^rule-[0-9a-z]{17}$` | The ID of the listener. |
| `name` | string | body | length 3..63; pattern `^(?!rule-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. |
| `isDefault` | boolean | body |  | Indicates whether this is the default rule. |
| `match` | [RuleMatch](shapes-1.md#rulematch) | body |  | The rule match. |
| `priority` | integer | body | range 1..2000 | The rule priority. |
| `action` | [RuleAction](shapes-1.md#ruleaction) | body |  | Information about the action for the specified listener rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateService`

- Updates the specified service.
- HTTP: `PATCH /services/{serviceIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-service`
- boto3: `update_service` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateService`

Request (`UpdateServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `certificateArn` | string | body | no | length ..2048; pattern `^(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:certificate/[0-9a-z-]+)?$` | The Amazon Resource Name (ARN) of the certificate. |
| `authType` | string | body | no |  | The type of IAM policy.<br>- `NONE`: The resource does not use an IAM policy. This is the default.<br>- `AWS_IAM`: The resource uses an IAM policy. When this type is used, auth is enabled and an auth policy is required. |
| `idleTimeoutSeconds` | integer | body | no | range 60..600 | The amount of time, in seconds, that a connection can remain idle (no data sent) before VPC Lattice closes it. The valid range is 60 to 600 seconds. If you don't specify a value, the default is 60 seconds. This setting does not change the maximum connection duration of 10 minutes; connections are still closed when they reach that limit. |
| `maxRequestDurationSeconds` | integer | body | no | range 60..1800 | The maximum amount of time, in seconds, that a request to the service can take, including a streamed response, before VPC Lattice ends it. The valid range is 60 to 1800 seconds (1 to 30 minutes). If you don't specify a value, the default is 900 seconds (15 minutes). This setting applies to HTTP and HTTPS listeners and has no effect on TLS passthrough listeners. |

Response (`UpdateServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `name` | string | body | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. |
| `customDomainName` | string | body | length 3..255 | The custom domain name of the service. |
| `certificateArn` | string | body | length ..2048; pattern `^(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:certificate/[0-9a-z-]+)?$` | The Amazon Resource Name (ARN) of the certificate. |
| `authType` | string | body |  | The type of IAM policy. |
| `idleTimeoutSeconds` | integer | body | range 60..600 | The amount of time, in seconds, that a connection can remain idle before VPC Lattice closes it. |
| `maxRequestDurationSeconds` | integer | body | range 60..1800 | The maximum amount of time, in seconds, that a request to the service can take before VPC Lattice ends it. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceNetwork`

- Updates the specified service network.
- HTTP: `PATCH /servicenetworks/{serviceNetworkIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-service-network`
- boto3: `update_service_network` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateServiceNetwork`
- Idempotent

Request (`UpdateServiceNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkIdentifier` | string | uri | yes | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID or ARN of the service network. |
| `authType` | string | body | yes |  | The type of IAM policy.<br>- `NONE`: The resource does not use an IAM policy. This is the default.<br>- `AWS_IAM`: The resource uses an IAM policy. When this type is used, auth is enabled and an auth policy is required. |

Response (`UpdateServiceNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `name` | string | body | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `arn` | string | body | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `authType` | string | body |  | The type of IAM policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceNetworkVpcAssociation`

- Updates the service network and VPC association. If you add a security group to the service network and VPC association, the association must continue to have at least one security group. You can add or edit security groups at any time. However, to remove all security groups, you must first delete the association and then recreate it without security groups.
- HTTP: `PATCH /servicenetworkvpcassociations/{serviceNetworkVpcAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-service-network-vpc-association`
- boto3: `update_service_network_vpc_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateServiceNetworkVpcAssociation`
- Idempotent

Request (`UpdateServiceNetworkVpcAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkVpcAssociationIdentifier` | string | uri | yes | length 17..2048; pattern `^((snva-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}))$` | The ID or ARN of the association. |
| `securityGroupIds` | list<string> | body | no | length 1..5 | The IDs of the security groups. |
| `privateDnsEnabled` | boolean | body | no |  | Indicates if private DNS is enabled for the VPC association. |
| `dnsOptions` | [DnsOptions](shapes-1.md#dnsoptions) | body | no |  | DNS options for the service network VPC association. |

Response (`UpdateServiceNetworkVpcAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^snva-[0-9a-z]{17}$` | The ID of the association. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `status` | string | body |  | The status. You can retry the operation if the status is `DELETE_FAILED`. However, if you retry it while the status is `DELETE_IN_PROGRESS`, there is no change in the status. |
| `createdBy` | string | body | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `securityGroupIds` | list<string> | body |  | The IDs of the security groups. |
| `privateDnsEnabled` | boolean | body |  | Indicates if private DNS is enabled for the VPC association. |
| `dnsOptions` | [DnsOptions](shapes-1.md#dnsoptions) | body |  | DNS options for the service network VPC association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTargetGroup`

- Updates the specified target group.
- HTTP: `PATCH /targetgroups/{targetGroupIdentifier}` (success 200)
- CLI: `aws vpc-lattice update-target-group`
- boto3: `update_target_group` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateTargetGroup`
- Idempotent

Request (`UpdateTargetGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetGroupIdentifier` | string | uri | yes | length 17..2048; pattern `^((tg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}))$` | The ID or ARN of the target group. |
| `healthCheck` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | body | yes |  | The health check configuration. |

Response (`UpdateTargetGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^tg-[0-9a-z]{17}$` | The ID of the target group. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the target group. |
| `name` | string | body | length 3..128; pattern `^(?!tg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the target group. |
| `type` | string | body |  | The target group type. |
| `config` | [TargetGroupConfig](shapes-1.md#targetgroupconfig) | body |  | The target group configuration. |
| `status` | string | body |  | The status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/vpc-lattice/2022-11-30/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/vpc-lattice/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
