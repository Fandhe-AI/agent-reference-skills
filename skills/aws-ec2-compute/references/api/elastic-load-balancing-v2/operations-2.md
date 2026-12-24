---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json
---

# Elastic Load Balancing operations (elastic-load-balancing-v2) (part 2/2)

## Signature / Usage

Operations of `elastic-load-balancing-v2` (sdkId `Elastic Load Balancing v2`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeTargetGroups`

- Describes the specified target groups or all of your target groups. By default, all target groups are described. Alternatively, you can specify one of the following to filter the results: the ARN of the load balancer, the names of one or more target groups, or the ARNs of one or more target groups.
- HTTP: `POST /` with `Action=DescribeTargetGroups`
- CLI: `aws elbv2 describe-target-groups`
- boto3: `describe_target_groups` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeTargetGroups`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `TargetGroups`

Request (`DescribeTargetGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `TargetGroupArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the target groups. |
| `Names` | list<string> | no |  | The names of the target groups. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeTargetGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetGroups` | list<[TargetGroup](shapes-1.md#targetgroup)> |  | Information about the target groups. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeTargetGroups`, lines 3718-3750 of the model file, verbatim): To describe a target group

```json
          {
            "title": "To describe a target group",
            "documentation": "This example describes the specified target group.",
            "input": {
              "TargetGroupArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
              ]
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
                  "LoadBalancerArns": [
                    "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
                  ],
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

### `DescribeTargetHealth`

- Describes the health of the specified targets or all of your targets.
- HTTP: `POST /` with `Action=DescribeTargetHealth`
- CLI: `aws elbv2 describe-target-health`
- boto3: `describe_target_health` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeTargetHealth`

Request (`DescribeTargetHealthInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the target group. |
| `Targets` | list<[TargetDescription](shapes-1.md#targetdescription)> | no |  | The targets. |
| `Include` | list<[DescribeTargetHealthInputIncludeEnum](shapes-1.md#describetargethealthinputincludeenum)> | no |  | Used to include anomaly detection information. |

Response (`DescribeTargetHealthOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetHealthDescriptions` | list<[TargetHealthDescription](shapes-1.md#targethealthdescription)> |  | Information about the health of the targets. |

Errors: [`HealthUnavailableException`](shapes-1.md#healthunavailableexception), [`InvalidTargetException`](shapes-1.md#invalidtargetexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeTargetHealth`, lines 3839-3870 of the model file, verbatim): To describe the health of the targets for a target group

```json
          {
            "title": "To describe the health of the targets for a target group",
            "documentation": "This example describes the health of the targets for the specified target group. One target is healthy but the other is not specified in an action, so it can't receive traffic from the load balancer.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
            },
            "output": {
              "TargetHealthDescriptions": [
                {
                  "Target": {
                    "Id": "i-0f76fade",
                    "Port": 80
                  },
                  "TargetHealth": {
                    "State": "unused",
                    "Reason": "Target.NotInUse",
                    "Description": "Given target group is not configured to receive traffic from ELB"
                  }
                },
                {
                  "HealthCheckPort": "80",
                  "Target": {
                    "Id": "i-0f76fade",
                    "Port": 80
                  },
                  "TargetHealth": {
                    "State": "healthy"
                  }
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeTargetHealth`, lines 3871-3897 of the model file, verbatim): To describe the health of a target

```json
          {
            "title": "To describe the health of a target",
            "documentation": "This example describes the health of the specified target. This target is healthy.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
              "Targets": [
                {
                  "Id": "i-0f76fade",
                  "Port": 80
                }
              ]
            },
            "output": {
              "TargetHealthDescriptions": [
                {
                  "HealthCheckPort": "80",
                  "Target": {
                    "Id": "i-0f76fade",
                    "Port": 80
                  },
                  "TargetHealth": {
                    "State": "healthy"
                  }
                }
              ]
            }
          }
```

### `DescribeTrustStoreAssociations`

- Describes all resources associated with the specified trust store.
- HTTP: `POST /` with `Action=DescribeTrustStoreAssociations`
- CLI: `aws elbv2 describe-trust-store-associations`
- boto3: `describe_trust_store_associations` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeTrustStoreAssociations`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `TrustStoreAssociations`, pageSize `PageSize`

Request (`DescribeTrustStoreAssociationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeTrustStoreAssociationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustStoreAssociations` | list<[TrustStoreAssociation](shapes-1.md#truststoreassociation)> |  | Information about the resources the trust store is associated to. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `DescribeTrustStoreRevocations`

- Describes the revocation files in use by the specified trust store or revocation files.
- HTTP: `POST /` with `Action=DescribeTrustStoreRevocations`
- CLI: `aws elbv2 describe-trust-store-revocations`
- boto3: `describe_trust_store_revocations` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeTrustStoreRevocations`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `TrustStoreRevocations`, pageSize `PageSize`

Request (`DescribeTrustStoreRevocationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |
| `RevocationIds` | list<long> | no |  | The revocation IDs of the revocation files you want to describe. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeTrustStoreRevocationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustStoreRevocations` | list<[DescribeTrustStoreRevocation](shapes-1.md#describetruststorerevocation)> |  | Information about the revocation file in the trust store. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`RevocationIdNotFoundException`](shapes-1.md#revocationidnotfoundexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `DescribeTrustStores`

- Describes all trust stores for the specified account.
- HTTP: `POST /` with `Action=DescribeTrustStores`
- CLI: `aws elbv2 describe-trust-stores`
- boto3: `describe_trust_stores` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeTrustStores`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `TrustStores`, pageSize `PageSize`

Request (`DescribeTrustStoresInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the trust store. |
| `Names` | list<string> | no |  | The names of the trust stores. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeTrustStoresOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustStores` | list<[TrustStore](shapes-2.md#truststore)> |  | Information about the trust stores. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `GetResourcePolicy`

- Retrieves the resource policy for a specified resource.
- HTTP: `POST /` with `Action=GetResourcePolicy`
- CLI: `aws elbv2 get-resource-policy`
- boto3: `get_resource_policy` (client `elbv2`)
- IAM actions: `elasticloadbalancing:GetResourcePolicy`

Request (`GetResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |

Response (`GetResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string | length 1.. | The content of the resource policy. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetResourcePolicy`, lines 5850-5856 of the model file, verbatim): Retrieve a resource policy

```json
          {
            "title": "Retrieve a resource policy",
            "documentation": "This example retrieves the resource policy for the specified trust store.",
            "input": {
              "ResourceArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:truststore/my-trust-store/73e2d6bc24d8a067"
            }
          }
```

### `GetTrustStoreCaCertificatesBundle`

- Retrieves the ca certificate bundle.<br>This action returns a pre-signed S3 URI which is active for ten minutes.
- HTTP: `POST /` with `Action=GetTrustStoreCaCertificatesBundle`
- CLI: `aws elbv2 get-trust-store-ca-certificates-bundle`
- boto3: `get_trust_store_ca_certificates_bundle` (client `elbv2`)
- IAM actions: `elasticloadbalancing:GetTrustStoreCaCertificatesBundle`

Request (`GetTrustStoreCaCertificatesBundleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |

Response (`GetTrustStoreCaCertificatesBundleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Location` | string |  | The ca certificate bundles Amazon S3 URI. |

Errors: [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `GetTrustStoreRevocationContent`

- Retrieves the specified revocation file.<br>This action returns a pre-signed S3 URI which is active for ten minutes.
- HTTP: `POST /` with `Action=GetTrustStoreRevocationContent`
- CLI: `aws elbv2 get-trust-store-revocation-content`
- boto3: `get_trust_store_revocation_content` (client `elbv2`)
- IAM actions: `elasticloadbalancing:GetTrustStoreRevocationContent`

Request (`GetTrustStoreRevocationContentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |
| `RevocationId` | long | yes |  | The revocation ID of the revocation file. |

Response (`GetTrustStoreRevocationContentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Location` | string |  | The revocation files Amazon S3 URI. |

Errors: [`RevocationIdNotFoundException`](shapes-1.md#revocationidnotfoundexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `ModifyCapacityReservation`

- Modifies the capacity reservation of the specified load balancer.<br>When modifying capacity reservation, you must include at least one `MinimumLoadBalancerCapacity` or `ResetCapacityReservation`.
- HTTP: `POST /` with `Action=ModifyCapacityReservation`
- CLI: `aws elbv2 modify-capacity-reservation`
- boto3: `modify_capacity_reservation` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyCapacityReservation`

Request (`ModifyCapacityReservationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |
| `MinimumLoadBalancerCapacity` | [MinimumLoadBalancerCapacity](shapes-1.md#minimumloadbalancercapacity) | no |  | The minimum load balancer capacity reserved. |
| `ResetCapacityReservation` | boolean | no |  | Resets the capacity reservation. |

Response (`ModifyCapacityReservationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LastModifiedTime` | timestamp |  | The last time the capacity reservation was modified. |
| `DecreaseRequestsRemaining` | integer |  | The amount of daily capacity decreases remaining. |
| `MinimumLoadBalancerCapacity` | [MinimumLoadBalancerCapacity](shapes-1.md#minimumloadbalancercapacity) |  | The requested minimum capacity reservation for the load balancer |
| `CapacityReservationState` | list<[ZonalCapacityReservationState](shapes-2.md#zonalcapacityreservationstate)> |  | The state of the capacity reservation. |

Errors: [`CapacityDecreaseRequestsLimitExceededException`](shapes-1.md#capacitydecreaserequestslimitexceededexception), [`CapacityReservationPendingException`](shapes-1.md#capacityreservationpendingexception), [`CapacityUnitsLimitExceededException`](shapes-1.md#capacityunitslimitexceededexception), [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`PriorRequestNotCompleteException`](shapes-1.md#priorrequestnotcompleteexception)

### `ModifyIpPools`

- [Application Load Balancers] Modify the IP pool associated to a load balancer.
- HTTP: `POST /` with `Action=ModifyIpPools`
- CLI: `aws elbv2 modify-ip-pools`
- boto3: `modify_ip_pools` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyIpPools`

Request (`ModifyIpPoolsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |
| `IpamPools` | [IpamPools](shapes-1.md#ipampools) | no |  | The IPAM pools to be modified. |
| `RemoveIpamPools` | list<[RemoveIpamPoolEnum](shapes-1.md#removeipampoolenum)> | no |  | Remove the IP pools in use by the load balancer. |

Response (`ModifyIpPoolsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPools` | [IpamPools](shapes-1.md#ipampools) |  | The IPAM pool ID. |

Errors: [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception)

### `ModifyListener`

- Replaces the specified properties of the specified listener. Any properties that you do not specify remain unchanged.<br>Changing the protocol from HTTPS to HTTP, or from TLS to TCP, removes the security policy and default certificate properties. If you change the protocol from HTTP to HTTPS, or from TCP to TLS, you must add the security policy and default certificate properties.<br>To add an item to a list, remove an item from a list, or update an item in a list, you must provide the entire list. For example, to add an action, specify a list with the current actions plus the new action.
- HTTP: `POST /` with `Action=ModifyListener`
- CLI: `aws elbv2 modify-listener`
- boto3: `modify_listener` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyListener`

Request (`ModifyListenerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Name (ARN) of the listener. |
| `Port` | integer | no | range 1..65535 | The port for connections from clients to the load balancer. You can't specify a port for a Gateway Load Balancer. |
| `Protocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol for connections from clients to the load balancer. Application Load Balancers support the HTTP and HTTPS protocols. Network Load Balancers support the TCP, TLS, UDP, TCP_UDP, QUIC, and TCP_QUIC protocols. You can’t change the protocol to UDP, TCP_UDP, QUIC, or TCP_QUIC if dual-stack mode is enabled. You can't specify a protocol for a Gateway Load Balancer. |
| `SslPolicy` | string | no |  | [HTTPS and TLS listeners] The security policy that defines which protocols and ciphers are supported.<br>We recommend `ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09`, which supports TLS 1.3 and TLS 1.2 and offers hybrid post-quantum key exchange. For more information about post-quantum cryptography, see [Migrating to quantum-resistant cryptography](http://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/) on the Amazon Web Services website.<br>- If you need a FIPS security policy, we recommend `ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09`.<br>- [Application Load Balancers] If you need a CNSA 2.0 security policy, we recommend `ELBSecurityPolicy-TLS13-1-2-CNSA2-INTEROP2-FIPS-PQ-2026-07`.<br>For more information, see [Security policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html) in the Application Load Balancers Guide or [Security policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html) in the Network Load Balancers Guide. |
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> | no |  | [HTTPS and TLS listeners] The default certificate for the listener. You must provide exactly one certificate. Set `CertificateArn` to the certificate ARN but do not set `IsDefault`. |
| `DefaultActions` | list<[Action](shapes-1.md#action)> | no |  | The actions for the default rule. |
| `AlpnPolicy` | list<string> | no |  | [TLS listeners] The name of the Application-Layer Protocol Negotiation (ALPN) policy. You can specify one policy name. The following are the possible values:<br>- `HTTP1Only`<br>- `HTTP2Only`<br>- `HTTP2Optional`<br>- `HTTP2Preferred`<br>- `None`<br>For more information, see [ALPN policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-listeners.html#alpn-policies) in the Network Load Balancers Guide. |
| `MutualAuthentication` | [MutualAuthenticationAttributes](shapes-1.md#mutualauthenticationattributes) | no |  | [HTTPS and TLS listeners] The mutual authentication configuration information. |

Response (`ModifyListenerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listeners` | list<[Listener](shapes-1.md#listener)> |  | Information about the modified listener. |

Errors: [`ALPNPolicyNotSupportedException`](shapes-1.md#alpnpolicynotsupportedexception), [`CertificateNotFoundException`](shapes-1.md#certificatenotfoundexception), [`DuplicateListenerException`](shapes-1.md#duplicatelistenerexception), [`IncompatibleProtocolsException`](shapes-1.md#incompatibleprotocolsexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidLoadBalancerActionException`](shapes-1.md#invalidloadbalanceractionexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`SSLPolicyNotFoundException`](shapes-1.md#sslpolicynotfoundexception), [`TargetGroupAssociationLimitException`](shapes-1.md#targetgroupassociationlimitexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TooManyActionsException`](shapes-1.md#toomanyactionsexception), [`TooManyCertificatesException`](shapes-1.md#toomanycertificatesexception), [`TooManyListenersException`](shapes-1.md#toomanylistenersexception), [`TooManyRegistrationsForTargetIdException`](shapes-1.md#toomanyregistrationsfortargetidexception), [`TooManyTargetsException`](shapes-1.md#toomanytargetsexception), [`TooManyUniqueTargetGroupsPerLoadBalancerException`](shapes-1.md#toomanyuniquetargetgroupsperloadbalancerexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception), [`TrustStoreNotReadyException`](shapes-1.md#truststorenotreadyexception), [`UnsupportedProtocolException`](shapes-2.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `ModifyListener`, lines 7253-7281 of the model file, verbatim): To change the default action for a listener

```json
          {
            "title": "To change the default action for a listener",
            "documentation": "This example changes the default action for the specified listener.",
            "input": {
              "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2",
              "DefaultActions": [
                {
                  "Type": "forward",
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-new-targets/2453ed029918f21f"
                }
              ]
            },
            "output": {
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "DefaultActions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-new-targets/2453ed029918f21f",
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

Example from the model (`smithy.api#examples` of `ModifyListener`, lines 7282-7315 of the model file, verbatim): To change the server certificate

```json
          {
            "title": "To change the server certificate",
            "documentation": "This example changes the server certificate for the specified HTTPS listener.",
            "input": {
              "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/0467ef3c8400ae65",
              "Certificates": [
                {
                  "CertificateArn": "arn:aws:iam::123456789012:server-certificate/my-new-server-cert"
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
                      "CertificateArn": "arn:aws:iam::123456789012:server-certificate/my-new-server-cert"
                    }
                  ],
                  "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
                  "Port": 443,
                  "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/0467ef3c8400ae65"
                }
              ]
            }
          }
```

### `ModifyListenerAttributes`

- Modifies the specified attributes of the specified listener.
- HTTP: `POST /` with `Action=ModifyListenerAttributes`
- CLI: `aws elbv2 modify-listener-attributes`
- boto3: `modify_listener_attributes` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyListenerAttributes`

Request (`ModifyListenerAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Name (ARN) of the listener. |
| `Attributes` | list<[ListenerAttribute](shapes-1.md#listenerattribute)> | yes |  | The listener attributes. |

Response (`ModifyListenerAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | list<[ListenerAttribute](shapes-1.md#listenerattribute)> |  | Information about the listener attributes. |

Errors: [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `ModifyLoadBalancerAttributes`

- Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer.<br>If any of the specified attributes can't be modified as requested, the call fails. Any existing attributes that you do not modify retain their current values.
- HTTP: `POST /` with `Action=ModifyLoadBalancerAttributes`
- CLI: `aws elbv2 modify-load-balancer-attributes`
- boto3: `modify_load_balancer_attributes` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyLoadBalancerAttributes`

Request (`ModifyLoadBalancerAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |
| `Attributes` | list<[LoadBalancerAttribute](shapes-1.md#loadbalancerattribute)> | yes | length 0..20 | The load balancer attributes. |

Response (`ModifyLoadBalancerAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | list<[LoadBalancerAttribute](shapes-1.md#loadbalancerattribute)> | length 0..20 | Information about the load balancer attributes. |

Errors: [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception)

Example from the model (`smithy.api#examples` of `ModifyLoadBalancerAttributes`, lines 7468-7504 of the model file, verbatim): To enable deletion protection

```json
          {
            "title": "To enable deletion protection",
            "documentation": "This example enables deletion protection for the specified load balancer.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
              "Attributes": [
                {
                  "Key": "deletion_protection.enabled",
                  "Value": "true"
                }
              ]
            },
            "output": {
              "Attributes": [
                {
                  "Value": "true",
                  "Key": "deletion_protection.enabled"
                },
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
                  "Value": "",
                  "Key": "access_logs.s3.bucket"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyLoadBalancerAttributes`, lines 7505-7541 of the model file, verbatim): To change the idle timeout

```json
          {
            "title": "To change the idle timeout",
            "documentation": "This example changes the idle timeout value for the specified load balancer.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
              "Attributes": [
                {
                  "Key": "idle_timeout.timeout_seconds",
                  "Value": "30"
                }
              ]
            },
            "output": {
              "Attributes": [
                {
                  "Value": "30",
                  "Key": "idle_timeout.timeout_seconds"
                },
                {
                  "Value": "false",
                  "Key": "access_logs.s3.enabled"
                },
                {
                  "Value": "",
                  "Key": "access_logs.s3.prefix"
                },
                {
                  "Value": "true",
                  "Key": "deletion_protection.enabled"
                },
                {
                  "Value": "",
                  "Key": "access_logs.s3.bucket"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyLoadBalancerAttributes`, lines 7542-7586 of the model file, verbatim): To enable access logs

```json
          {
            "title": "To enable access logs",
            "documentation": "This example enables access logs for the specified load balancer. Note that the S3 bucket must exist in the same region as the load balancer and must have a policy attached that grants access to the Elastic Load Balancing service.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
              "Attributes": [
                {
                  "Key": "access_logs.s3.enabled",
                  "Value": "true"
                },
                {
                  "Key": "access_logs.s3.bucket",
                  "Value": "my-loadbalancer-logs"
                },
                {
                  "Key": "access_logs.s3.prefix",
                  "Value": "myapp"
                }
              ]
            },
            "output": {
              "Attributes": [
                {
                  "Value": "true",
                  "Key": "access_logs.s3.enabled"
                },
                {
                  "Value": "my-load-balancer-logs",
                  "Key": "access_logs.s3.bucket"
                },
                {
                  "Value": "myapp",
                  "Key": "access_logs.s3.prefix"
                },
                {
                  "Value": "60",
                  "Key": "idle_timeout.timeout_seconds"
                },
                {
                  "Value": "false",
                  "Key": "deletion_protection.enabled"
                }
              ]
            }
          }
```

### `ModifyRule`

- Replaces the specified properties of the specified rule. Any properties that you do not specify are unchanged.<br>To add an item to a list, remove an item from a list, or update an item in a list, you must provide the entire list. For example, to add an action, specify a list with the current actions plus the new action.
- HTTP: `POST /` with `Action=ModifyRule`
- CLI: `aws elbv2 modify-rule`
- boto3: `modify_rule` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyRule`

Request (`ModifyRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | yes |  | The Amazon Resource Name (ARN) of the rule. |
| `Conditions` | list<[RuleCondition](shapes-1.md#rulecondition)> | no |  | The conditions. |
| `Actions` | list<[Action](shapes-1.md#action)> | no |  | The actions. |
| `Transforms` | list<[RuleTransform](shapes-2.md#ruletransform)> | no |  | The transforms to apply to requests that match this rule. You can add one host header rewrite transform and one URL rewrite transform. If you specify `Transforms`, you can't specify `ResetTransforms`. |
| `ResetTransforms` | boolean | no |  | Indicates whether to remove all transforms from the rule. If you specify `ResetTransforms`, you can't specify `Transforms`. |

Response (`ModifyRuleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rules` | list<[Rule](shapes-2.md#rule)> |  | Information about the modified rule. |

Errors: [`IncompatibleProtocolsException`](shapes-1.md#incompatibleprotocolsexception), [`InvalidLoadBalancerActionException`](shapes-1.md#invalidloadbalanceractionexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`RuleNotFoundException`](shapes-1.md#rulenotfoundexception), [`TargetGroupAssociationLimitException`](shapes-1.md#targetgroupassociationlimitexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TooManyActionsException`](shapes-1.md#toomanyactionsexception), [`TooManyRegistrationsForTargetIdException`](shapes-1.md#toomanyregistrationsfortargetidexception), [`TooManyTargetsException`](shapes-1.md#toomanytargetsexception), [`TooManyUniqueTargetGroupsPerLoadBalancerException`](shapes-1.md#toomanyuniquetargetgroupsperloadbalancerexception), [`UnsupportedProtocolException`](shapes-2.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `ModifyRule`, lines 7674-7711 of the model file, verbatim): To modify a rule

```json
          {
            "title": "To modify a rule",
            "documentation": "This example modifies the condition for the specified rule.",
            "input": {
              "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/9683b2d02a6cabee",
              "Conditions": [
                {
                  "Field": "path-pattern",
                  "Values": [
                    "/images/*"
                  ]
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
                        "/images/*"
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

Example from the model (`smithy.api#examples` of `ModifyRule`, lines 7712-7747 of the model file, verbatim): To modify a Network Load Balancer listener rule

```json
          {
            "title": "To modify a Network Load Balancer listener rule",
            "documentation": "This example modifies an NLB listener rule to forward traffic to a different target group.",
            "input": {
              "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/net/my-nlb/1234567890abcdef/1234567890abcdef/1234567890abcdef",
              "Actions": [
                {
                  "Type": "forward",
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-new-ipv4-targets/1234567890abcdef"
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
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-new-ipv4-targets/1234567890abcdef",
                      "Type": "forward"
                    }
                  ]
                }
              ]
            }
          }
```

### `ModifyTargetGroup`

- Modifies the health checks used when evaluating the health state of the targets in the specified target group.
- HTTP: `POST /` with `Action=ModifyTargetGroup`
- CLI: `aws elbv2 modify-target-group`
- boto3: `modify_target_group` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyTargetGroup`

Request (`ModifyTargetGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the target group. |
| `HealthCheckProtocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol the load balancer uses when performing health checks on targets. For Application Load Balancers, the default is HTTP. For Network Load Balancers and Gateway Load Balancers, the default is TCP. The TCP protocol is not supported for health checks if the protocol of the target group is HTTP or HTTPS. It is supported for health checks only if the protocol of the target group is TCP, TLS, UDP, or TCP_UDP. The GENEVE, TLS, UDP, TCP_UDP, QUIC, and TCP_QUIC protocols are not supported for health checks. |
| `HealthCheckPort` | string | no |  | The port the load balancer uses when performing health checks on targets. |
| `HealthCheckPath` | string | no | length 1..1024 | [HTTP/HTTPS health checks] The destination for health checks on the targets.<br>[HTTP1 or HTTP2 protocol version] The ping path. The default is /.<br>[GRPC protocol version] The path of a custom health check method with the format /package.service/method. The default is /Amazon Web Services.ALB/healthcheck. |
| `HealthCheckEnabled` | boolean | no |  | Indicates whether health checks are enabled. If the target type is `lambda`, health checks are disabled by default but can be enabled. If the target type is `instance`, `ip`, or `alb`, health checks are always enabled and can't be disabled. |
| `HealthCheckIntervalSeconds` | integer | no | range 5..300 | The approximate amount of time, in seconds, between health checks of an individual target. |
| `HealthCheckTimeoutSeconds` | integer | no | range 2..120 | [HTTP/HTTPS health checks] The amount of time, in seconds, during which no response means a failed health check. |
| `HealthyThresholdCount` | integer | no | range 2..10 | The number of consecutive health checks successes required before considering an unhealthy target healthy. |
| `UnhealthyThresholdCount` | integer | no | range 2..10 | The number of consecutive health check failures required before considering the target unhealthy. |
| `Matcher` | [Matcher](shapes-1.md#matcher) | no |  | [HTTP/HTTPS health checks] The HTTP or gRPC codes to use when checking for a successful response from a target. For target groups with a protocol of TCP, TCP_UDP, UDP or TLS the range is 200-599. For target groups with a protocol of HTTP or HTTPS, the range is 200-499. For target groups with a protocol of GENEVE, the range is 200-399. |

Response (`ModifyTargetGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetGroups` | list<[TargetGroup](shapes-1.md#targetgroup)> |  | Information about the modified target group. |

Errors: [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception)

Example from the model (`smithy.api#examples` of `ModifyTargetGroup`, lines 7824-7855 of the model file, verbatim): To modify the health check configuration for a target group

```json
          {
            "title": "To modify the health check configuration for a target group",
            "documentation": "This example changes the configuration of the health checks used to evaluate the health of the targets for the specified target group.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-https-targets/2453ed029918f21f",
              "HealthCheckProtocol": "HTTPS",
              "HealthCheckPort": "443"
            },
            "output": {
              "TargetGroups": [
                {
                  "HealthCheckIntervalSeconds": 30,
                  "VpcId": "vpc-3ac0fb5f",
                  "Protocol": "HTTPS",
                  "HealthCheckTimeoutSeconds": 5,
                  "HealthCheckProtocol": "HTTPS",
                  "LoadBalancerArns": [
                    "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
                  ],
                  "UnhealthyThresholdCount": 2,
                  "HealthyThresholdCount": 5,
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-https-targets/2453ed029918f21f",
                  "Matcher": {
                    "HttpCode": "200"
                  },
                  "HealthCheckPort": "443",
                  "Port": 443,
                  "TargetGroupName": "my-https-targets"
                }
              ]
            }
          }
```

### `ModifyTargetGroupAttributes`

- Modifies the specified attributes of the specified target group.
- HTTP: `POST /` with `Action=ModifyTargetGroupAttributes`
- CLI: `aws elbv2 modify-target-group-attributes`
- boto3: `modify_target_group_attributes` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyTargetGroupAttributes`

Request (`ModifyTargetGroupAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the target group. |
| `Attributes` | list<[TargetGroupAttribute](shapes-1.md#targetgroupattribute)> | yes |  | The target group attributes. |

Response (`ModifyTargetGroupAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | list<[TargetGroupAttribute](shapes-1.md#targetgroupattribute)> |  | Information about the target group attributes. |

Errors: [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception)

Example from the model (`smithy.api#examples` of `ModifyTargetGroupAttributes`, lines 7878-7910 of the model file, verbatim): To modify the deregistration delay timeout

```json
          {
            "title": "To modify the deregistration delay timeout",
            "documentation": "This example sets the deregistration delay timeout to the specified value for the specified target group.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
              "Attributes": [
                {
                  "Key": "deregistration_delay.timeout_seconds",
                  "Value": "600"
                }
              ]
            },
            "output": {
              "Attributes": [
                {
                  "Value": "false",
                  "Key": "stickiness.enabled"
                },
                {
                  "Value": "600",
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

### `ModifyTrustStore`

- Update the ca certificate bundle for the specified trust store.
- HTTP: `POST /` with `Action=ModifyTrustStore`
- CLI: `aws elbv2 modify-trust-store`
- boto3: `modify_trust_store` (client `elbv2`)
- IAM actions: `elasticloadbalancing:ModifyTrustStore`

Request (`ModifyTrustStoreInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |
| `CaCertificatesBundleS3Bucket` | string | yes |  | The Amazon S3 bucket for the ca certificates bundle. |
| `CaCertificatesBundleS3Key` | string | yes |  | The Amazon S3 path for the ca certificates bundle. |
| `CaCertificatesBundleS3ObjectVersion` | string | no |  | The Amazon S3 object version for the ca certificates bundle. If undefined the current version is used. |

Response (`ModifyTrustStoreOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustStores` | list<[TrustStore](shapes-2.md#truststore)> |  | Information about the modified trust store. |

Errors: [`CaCertificatesBundleNotFoundException`](shapes-1.md#cacertificatesbundlenotfoundexception), [`InvalidCaCertificatesBundleException`](shapes-1.md#invalidcacertificatesbundleexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `RegisterTargets`

- Registers the specified targets with the specified target group.<br>If the target is an EC2 instance, it must be in the `running` state when you register it.<br>By default, the load balancer routes requests to registered targets using the protocol and port for the target group. Alternatively, you can override the port for a target when you register it. You can register each EC2 instance or IP address with the same target group multiple times using different ports.<br>For more information, see the following:<br>- [Register targets for your Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-register-targets.html)<br>- [Register targets for your Network Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/target-group-register-targets.html)<br>- [Register targets for your Gateway Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/target-group-register-targets.html)
- HTTP: `POST /` with `Action=RegisterTargets`
- CLI: `aws elbv2 register-targets`
- boto3: `register_targets` (client `elbv2`)
- IAM actions: `elasticloadbalancing:RegisterTargets`

Request (`RegisterTargetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the target group. |
| `Targets` | list<[TargetDescription](shapes-1.md#targetdescription)> | yes |  | The targets. |

Response (`RegisterTargetsOutput`):

(no members)

Errors: [`InvalidTargetException`](shapes-1.md#invalidtargetexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TooManyRegistrationsForTargetIdException`](shapes-1.md#toomanyregistrationsfortargetidexception), [`TooManyTargetsException`](shapes-1.md#toomanytargetsexception)

Example from the model (`smithy.api#examples` of `RegisterTargets`, lines 8583-8597 of the model file, verbatim): To register targets with a target group

```json
          {
            "title": "To register targets with a target group",
            "documentation": "This example registers the specified instances with the specified target group.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
              "Targets": [
                {
                  "Id": "i-80c8dd94"
                },
                {
                  "Id": "i-ceddcd4d"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `RegisterTargets`, lines 8598-8614 of the model file, verbatim): To register targets with a target group using port overrides

```json
          {
            "title": "To register targets with a target group using port overrides",
            "documentation": "This example registers the specified instance with the specified target group using multiple ports. This enables you to register ECS containers on the same instance as targets in the target group.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-new-targets/3bb63f11dfb0faf9",
              "Targets": [
                {
                  "Id": "i-80c8dd94",
                  "Port": 80
                },
                {
                  "Id": "i-80c8dd94",
                  "Port": 766
                }
              ]
            }
          }
```

### `RemoveListenerCertificates`

- Removes the specified certificate from the certificate list for the specified HTTPS or TLS listener.
- HTTP: `POST /` with `Action=RemoveListenerCertificates`
- CLI: `aws elbv2 remove-listener-certificates`
- boto3: `remove_listener_certificates` (client `elbv2`)
- IAM actions: `elasticloadbalancing:RemoveListenerCertificates`

Request (`RemoveListenerCertificatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Name (ARN) of the listener. |
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> | yes |  | The certificate to remove. You can specify one certificate per call. Set `CertificateArn` to the certificate ARN but do not set `IsDefault`. |

Response (`RemoveListenerCertificatesOutput`):

(no members)

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception)

### `RemoveTags`

- Removes the specified tags from the specified Elastic Load Balancing resources. You can remove the tags for one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or rules.
- HTTP: `POST /` with `Action=RemoveTags`
- CLI: `aws elbv2 remove-tags`
- boto3: `remove_tags` (client `elbv2`)
- IAM actions: `elasticloadbalancing:RemoveTags`

Request (`RemoveTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArns` | list<string> | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | yes |  | The tag keys for the tags to remove. |

Response (`RemoveTagsOutput`):

(no members)

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`RuleNotFoundException`](shapes-1.md#rulenotfoundexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

Example from the model (`smithy.api#examples` of `RemoveTags`, lines 8748-8760 of the model file, verbatim): To remove tags from a load balancer

```json
          {
            "title": "To remove tags from a load balancer",
            "documentation": "This example removes the specified tags from the specified load balancer.",
            "input": {
              "ResourceArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
              ],
              "TagKeys": [
                "project",
                "department"
              ]
            }
          }
```

### `RemoveTrustStoreRevocations`

- Removes the specified revocation file from the specified trust store.
- HTTP: `POST /` with `Action=RemoveTrustStoreRevocations`
- CLI: `aws elbv2 remove-trust-store-revocations`
- boto3: `remove_trust_store_revocations` (client `elbv2`)
- IAM actions: `elasticloadbalancing:RemoveTrustStoreRevocations`

Request (`RemoveTrustStoreRevocationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |
| `RevocationIds` | list<long> | yes |  | The revocation IDs of the revocation files you want to remove. |

Response (`RemoveTrustStoreRevocationsOutput`):

(no members)

Errors: [`RevocationIdNotFoundException`](shapes-1.md#revocationidnotfoundexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `SetIpAddressType`

- Sets the type of IP addresses used by the subnets of the specified load balancer.
- HTTP: `POST /` with `Action=SetIpAddressType`
- CLI: `aws elbv2 set-ip-address-type`
- boto3: `set_ip_address_type` (client `elbv2`)
- IAM actions: `elasticloadbalancing:SetIpAddressType`

Request (`SetIpAddressTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | yes |  | The IP address type. Internal load balancers must use `ipv4`.<br>[Application Load Balancers] The possible values are `ipv4` (IPv4 addresses), `dualstack` (IPv4 and IPv6 addresses), and `dualstack-without-public-ipv4` (public IPv6 addresses and private IPv4 and IPv6 addresses).<br>Application Load Balancer authentication supports IPv4 addresses only when connecting to an Identity Provider (IdP) or Amazon Cognito endpoint. Without a public IPv4 address the load balancer can't complete the authentication process, resulting in HTTP 500 errors.<br>[Network Load Balancers and Gateway Load Balancers] The possible values are `ipv4` (IPv4 addresses) and `dualstack` (IPv4 and IPv6 addresses). |

Response (`SetIpAddressTypeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) |  | The IP address type. |

Errors: [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidSubnetException`](shapes-1.md#invalidsubnetexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception)

### `SetRulePriorities`

- Sets the priorities of the specified rules.<br>You can reorder the rules as long as there are no priority conflicts in the new order. Any existing rules that you do not specify retain their current priority.
- HTTP: `POST /` with `Action=SetRulePriorities`
- CLI: `aws elbv2 set-rule-priorities`
- boto3: `set_rule_priorities` (client `elbv2`)
- IAM actions: `elasticloadbalancing:SetRulePriorities`

Request (`SetRulePrioritiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulePriorities` | list<[RulePriorityPair](shapes-1.md#ruleprioritypair)> | yes |  | The rule priorities. |

Response (`SetRulePrioritiesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rules` | list<[Rule](shapes-2.md#rule)> |  | Information about the rules. |

Errors: [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`PriorityInUseException`](shapes-1.md#priorityinuseexception), [`RuleNotFoundException`](shapes-1.md#rulenotfoundexception)

Example from the model (`smithy.api#examples` of `SetRulePriorities`, lines 9348-9382 of the model file, verbatim): To set the rule priority

```json
          {
            "title": "To set the rule priority",
            "documentation": "This example sets the priority of the specified rule.",
            "input": {
              "RulePriorities": [
                {
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/1291d13826f405c3",
                  "Priority": 5
                }
              ]
            },
            "output": {
              "Rules": [
                {
                  "Priority": "5",
                  "Conditions": [
                    {
                      "Field": "path-pattern",
                      "Values": [
                        "/img/*"
                      ]
                    }
                  ],
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/1291d13826f405c3",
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
          }
```

### `SetSecurityGroups`

- Associates the specified security groups with the specified Application Load Balancer or Network Load Balancer. The specified security groups override the previously associated security groups.<br>You can't perform this operation on a Network Load Balancer unless you specified a security group for the load balancer when you created it.<br>You can't associate a security group with a Gateway Load Balancer.
- HTTP: `POST /` with `Action=SetSecurityGroups`
- CLI: `aws elbv2 set-security-groups`
- boto3: `set_security_groups` (client `elbv2`)
- IAM actions: `elasticloadbalancing:SetSecurityGroups`

Request (`SetSecurityGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |
| `SecurityGroups` | list<string> | yes |  | The IDs of the security groups. |
| `EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic` | [EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum](shapes-1.md#enforcesecuritygroupinboundrulesonprivatelinktrafficenum) | no |  | Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through Amazon Web Services PrivateLink. Applies only if the load balancer has an associated security group. The default is `on`. |

Response (`SetSecurityGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityGroupIds` | list<string> |  | The IDs of the security groups associated with the load balancer. |
| `EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic` | [EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum](shapes-1.md#enforcesecuritygroupinboundrulesonprivatelinktrafficenum) |  | Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through Amazon Web Services PrivateLink. |

Errors: [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidSecurityGroupException`](shapes-1.md#invalidsecuritygroupexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception)

Example from the model (`smithy.api#examples` of `SetSecurityGroups`, lines 9438-9452 of the model file, verbatim): To associate a security group with a load balancer

```json
          {
            "title": "To associate a security group with a load balancer",
            "documentation": "This example associates the specified security group with the specified load balancer.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
              "SecurityGroups": [
                "sg-5943793c"
              ]
            },
            "output": {
              "SecurityGroupIds": [
                "sg-5943793c"
              ]
            }
          }
```

### `SetSubnets`

- Enables the Availability Zones for the specified public subnets for the specified Application Load Balancer, Network Load Balancer or Gateway Load Balancer. The specified subnets replace the previously enabled subnets.
- HTTP: `POST /` with `Action=SetSubnets`
- CLI: `aws elbv2 set-subnets`
- boto3: `set_subnets` (client `elbv2`)
- IAM actions: `elasticloadbalancing:SetSubnets`

Request (`SetSubnetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |
| `Subnets` | list<string> | no |  | The IDs of the public subnets. You can specify only one subnet per Availability Zone. You must specify either subnets or subnet mappings.<br>[Application Load Balancers] You must specify subnets from at least two Availability Zones.<br>[Application Load Balancers on Outposts] You must specify one Outpost subnet.<br>[Application Load Balancers on Local Zones] You can specify subnets from one or more Local Zones.<br>[Network Load Balancers] You can specify subnets from one or more Availability Zones.<br>[Gateway Load Balancers] You can specify subnets from one or more Availability Zones. You must include all subnets that were enabled previously, with their existing configurations, plus any additional subnets. |
| `SubnetMappings` | list<[SubnetMapping](shapes-1.md#subnetmapping)> | no |  | The IDs of the public subnets. You can specify only one subnet per Availability Zone. You must specify either subnets or subnet mappings.<br>[Application Load Balancers] You must specify subnets from at least two Availability Zones. You can't specify Elastic IP addresses for your subnets.<br>[Application Load Balancers on Outposts] You must specify one Outpost subnet.<br>[Application Load Balancers on Local Zones] You can specify subnets from one or more Local Zones.<br>[Network Load Balancers] You can specify subnets from one or more Availability Zones. You can specify one Elastic IP address per subnet if you need static IP addresses for your internet-facing load balancer. For internal load balancers, you can specify one private IP address per subnet from the IPv4 range of the subnet. For internet-facing load balancer, you can specify one IPv6 address per subnet.<br>[Gateway Load Balancers] You can specify subnets from one or more Availability Zones. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type.<br>[Application Load Balancers] The possible values are `ipv4` (IPv4 addresses), `dualstack` (IPv4 and IPv6 addresses), and `dualstack-without-public-ipv4` (public IPv6 addresses and private IPv4 and IPv6 addresses).<br>[Network Load Balancers and Gateway Load Balancers] The possible values are `ipv4` (IPv4 addresses) and `dualstack` (IPv4 and IPv6 addresses). |
| `EnablePrefixForIpv6SourceNat` | [EnablePrefixForIpv6SourceNatEnum](shapes-1.md#enableprefixforipv6sourcenatenum) | no |  | [Network Load Balancers with UDP listeners] Indicates whether to use an IPv6 prefix from each subnet for source NAT. The IP address type must be `dualstack`. The default value is `off`. |

Response (`SetSubnetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> |  | Information about the subnets. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) |  | The IP address type. |
| `EnablePrefixForIpv6SourceNat` | [EnablePrefixForIpv6SourceNatEnum](shapes-1.md#enableprefixforipv6sourcenatenum) |  | [Network Load Balancers] Indicates whether to use an IPv6 prefix from each subnet for source NAT. |

Errors: [`AllocationIdNotFoundException`](shapes-1.md#allocationidnotfoundexception), [`AvailabilityZoneNotSupportedException`](shapes-1.md#availabilityzonenotsupportedexception), [`CapacityReservationPendingException`](shapes-1.md#capacityreservationpendingexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidSubnetException`](shapes-1.md#invalidsubnetexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`SubnetNotFoundException`](shapes-1.md#subnetnotfoundexception)

Example from the model (`smithy.api#examples` of `SetSubnets`, lines 9540-9562 of the model file, verbatim): To enable Availability Zones for a load balancer

```json
          {
            "title": "To enable Availability Zones for a load balancer",
            "documentation": "This example enables the Availability Zones for the specified subnets for the specified load balancer.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
              "Subnets": [
                "subnet-8360a9e7",
                "subnet-b7d581c0"
              ]
            },
            "output": {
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
