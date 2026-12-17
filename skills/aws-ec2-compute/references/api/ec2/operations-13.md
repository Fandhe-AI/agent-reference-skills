---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 13/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DisableIpamOrganizationAdminAccount`

- Disable the IPAM account. For more information, see [Enable integration with Organizations](https://docs.aws.amazon.com/vpc/latest/ipam/enable-integ-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=DisableIpamOrganizationAdminAccount`
- CLI: `aws ec2 disable-ipam-organization-admin-account`
- boto3: `disable_ipam_organization_admin_account` (client `ec2`)
- IAM actions: `ec2:DisableIpamOrganizationAdminAccount`

Request (`DisableIpamOrganizationAdminAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `DelegatedAdminAccountId` | string | yes |  | The Organizations member account ID that you want to disable as IPAM account. |

Response (`DisableIpamOrganizationAdminAccountResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Success` | boolean |  | The result of disabling the IPAM account. |

### `DisableIpamPolicy`

- Disables an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.
- HTTP: `POST /` with `Action=DisableIpamPolicy`
- CLI: `aws ec2 disable-ipam-policy`
- boto3: `disable_ipam_policy` (client `ec2`)
- IAM actions: `ec2:DisableIpamPolicy`

Request (`DisableIpamPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPolicyId` | string | yes |  | The ID of the IPAM policy to disable. |
| `OrganizationTargetId` | string | no |  | The ID of the Amazon Web Services Organizations target for which to disable the IPAM policy. This parameter is required only when IPAM is integrated with Amazon Web Services Organizations. When IPAM is not integrated with Amazon Web Services Organizations, omit this parameter and the policy will be disabled for the current account.<br>A target can be an individual Amazon Web Services account or an entity within an Amazon Web Services Organization to which an IPAM policy can be applied. |

Response (`DisableIpamPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns true if the IPAM policy was successfully disabled. |

### `DisableRouteServerPropagation`

- Disables route propagation from a route server to a specified route table.<br>When enabled, route server propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route propagation.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DisableRouteServerPropagation`
- CLI: `aws ec2 disable-route-server-propagation`
- boto3: `disable_route_server_propagation` (client `ec2`)
- IAM actions: `ec2:DisableRouteServerPropagation`

Request (`DisableRouteServerPropagationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server for which to disable propagation. |
| `RouteTableId` | string | yes |  | The ID of the route table for which to disable route server propagation. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableRouteServerPropagationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerPropagation` | [RouteServerPropagation](shapes-9.md#routeserverpropagation) |  | Information about the disabled route server propagation. |

### `DisableSerialConsoleAccess`

- Disables access to the EC2 serial console of all instances for your account. By default, access to the EC2 serial console is disabled for your account. For more information, see [Manage account access to the EC2 serial console](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configure-access-to-serial-console.html#serial-console-account-access) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableSerialConsoleAccess`
- CLI: `aws ec2 disable-serial-console-access`
- boto3: `disable_serial_console_access` (client `ec2`)
- IAM actions: `ec2:DisableSerialConsoleAccess`

Request (`DisableSerialConsoleAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableSerialConsoleAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SerialConsoleAccessEnabled` | boolean |  | If `true`, access to the EC2 serial console of all instances is enabled for your account. If `false`, access to the EC2 serial console of all instances is disabled for your account. |

### `DisableSnapshotBlockPublicAccess`

- Disables the block public access for snapshots setting at the account level for the specified Amazon Web Services Region. After you disable block public access for snapshots in a Region, users can publicly share snapshots in that Region.<br>Important:<br>Enabling block public access for snapshots in block-all-sharing mode does not change the permissions for snapshots that are already publicly shared. Instead, it prevents these snapshots from be publicly visible and publicly accessible. Therefore, the attributes for these snapshots still indicate that they are publicly shared, even though they are not publicly available.<br>If you disable block public access , these snapshots will become publicly available again.<br>For more information, see [Block public access for snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/block-public-access-snapshots.html) in the Amazon EBS User Guide .
- HTTP: `POST /` with `Action=DisableSnapshotBlockPublicAccess`
- CLI: `aws ec2 disable-snapshot-block-public-access`
- boto3: `disable_snapshot_block_public_access` (client `ec2`)
- IAM actions: `ec2:DisableSnapshotBlockPublicAccess`

Request (`DisableSnapshotBlockPublicAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableSnapshotBlockPublicAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [SnapshotBlockPublicAccessState](shapes-10.md#snapshotblockpublicaccessstate) |  | Returns `unblocked` if the request succeeds. |

### `DisableTransitGatewayRouteTablePropagation`

- Disables the specified resource attachment from propagating routes to the specified propagation route table.
- HTTP: `POST /` with `Action=DisableTransitGatewayRouteTablePropagation`
- CLI: `aws ec2 disable-transit-gateway-route-table-propagation`
- boto3: `disable_transit_gateway_route_table_propagation` (client `ec2`)
- IAM actions: `ec2:DisableTransitGatewayRouteTablePropagation`

Request (`DisableTransitGatewayRouteTablePropagationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the propagation route table. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TransitGatewayRouteTableAnnouncementId` | string | no |  | The ID of the route table announcement. |

Response (`DisableTransitGatewayRouteTablePropagationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Propagation` | [TransitGatewayPropagation](shapes-13.md#transitgatewaypropagation) |  | Information about route propagation. |

### `DisableVgwRoutePropagation`

- Disables a virtual private gateway (VGW) from propagating routes to a specified route table of a VPC.
- HTTP: `POST /` with `Action=DisableVgwRoutePropagation`
- CLI: `aws ec2 disable-vgw-route-propagation`
- boto3: `disable_vgw_route_propagation` (client `ec2`)
- IAM actions: `ec2:DisableVgwRoutePropagation`

Request (`DisableVgwRoutePropagationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayId` | string | yes |  | The ID of the virtual private gateway. |
| `RouteTableId` | string | yes |  | The ID of the route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DisableVgwRoutePropagation`, lines 64313-64320 of the model file, verbatim): To disable route propagation

```json
          {
            "title": "To disable route propagation",
            "documentation": "This example disables the specified virtual private gateway from propagating static routes to the specified route table.",
            "input": {
              "RouteTableId": "rtb-22574640",
              "GatewayId": "vgw-9a4cacf3"
            }
          }
```

### `DisableVpcClassicLink`

- Note:<br>This action is deprecated.<br>Disables ClassicLink for a VPC. You cannot disable ClassicLink for a VPC that has EC2-Classic instances linked to it.
- HTTP: `POST /` with `Action=DisableVpcClassicLink`
- CLI: `aws ec2 disable-vpc-classic-link`
- boto3: `disable_vpc_classic_link` (client `ec2`)
- IAM actions: `ec2:DisableVpcClassicLink`

Request (`DisableVpcClassicLinkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcId` | string | yes |  | The ID of the VPC. |

Response (`DisableVpcClassicLinkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisableVpcClassicLinkDnsSupport`

- Note:<br>This action is deprecated.<br>Disables ClassicLink DNS support for a VPC. If disabled, DNS hostnames resolve to public IP addresses when addressed between a linked EC2-Classic instance and instances in the VPC to which it's linked.<br>You must specify a VPC ID in the request.
- HTTP: `POST /` with `Action=DisableVpcClassicLinkDnsSupport`
- CLI: `aws ec2 disable-vpc-classic-link-dns-support`
- boto3: `disable_vpc_classic_link_dns_support` (client `ec2`)
- IAM actions: `ec2:DisableVpcClassicLinkDnsSupport`

Request (`DisableVpcClassicLinkDnsSupportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no |  | The ID of the VPC. |

Response (`DisableVpcClassicLinkDnsSupportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisassociateAddress`

- Disassociates an Elastic IP address from the instance or network interface it's associated with.<br>This is an idempotent operation. If you perform the operation more than once, Amazon EC2 doesn't return an error.<br>An address cannot be disassociated if the all of the following conditions are met:<br>- Network interface has a `publicDualStackDnsName` publicDnsName<br>- Public IPv4 address is the primary public IPv4 address<br>- Network interface only has one remaining public IPv4 address
- HTTP: `POST /` with `Action=DisassociateAddress`
- CLI: `aws ec2 disassociate-address`
- boto3: `disassociate_address` (client `ec2`)
- IAM actions: `ec2:DisassociateAddress`

Request (`DisassociateAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The association ID. This parameter is required. |
| `PublicIp` | string | no |  | Deprecated. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `DisassociateAddress`, lines 64463-64469 of the model file, verbatim): To disassociate an Elastic IP address

```json
          {
            "title": "To disassociate an Elastic IP address",
            "documentation": "This example disassociates an Elastic IP address from an instance.",
            "input": {
              "AssociationId": "eipassoc-2bebb745"
            }
          }
```

### `DisassociateApplicationStatusCheck`

- Disassociates an application status check from instances or [tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html). After disassociation, health monitoring stops for the affected instances. The following rules apply:<br>- You must specify either `TargetTagAssociations` or `InstanceIds`, but not both. Specifying both results in an `InvalidParameterCombination` error.<br>- The application status check must already exist and belong to your account.<br>- Tag keys must not be blank.
- HTTP: `POST /` with `Action=DisassociateApplicationStatusCheck`
- CLI: `aws ec2 disassociate-application-status-check`
- boto3: `disassociate_application_status_check` (client `ec2`)
- IAM actions: `ec2:DisassociateApplicationStatusCheck`

Request (`DisassociateApplicationStatusCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | yes |  | The ID of the application status check to disassociate. |
| `TargetTagAssociations` | list<[CustomTagKeyValueRequestPair](shapes-2.md#customtagkeyvaluerequestpair)> | no |  | The [tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) to disassociate from the application status check. Specify the same key-value pairs that were used during association. |
| `InstanceIds` | list<string> | no |  | The IDs of the instances to disassociate from the application status check. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateApplicationStatusCheckResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulResults` | list<[SuccessfulAssociationResponseObject](shapes-10.md#successfulassociationresponseobject)> |  | The associations that were successfully removed. |
| `UnsuccessfulResults` | list<[UnsuccessfulAssociationResponseObject](shapes-13.md#unsuccessfulassociationresponseobject)> |  | The associations that failed to be removed. |

Example from the model (`smithy.api#examples` of `DisassociateApplicationStatusCheck`, lines 64512-64534 of the model file, verbatim): To disassociate an application status check from tags

```json
          {
            "title": "To disassociate an application status check from tags",
            "documentation": "This example disassociates an application status check from instances matching the specified tag.",
            "input": {
              "ApplicationStatusCheckId": "asc-0123456789abcdef0",
              "TargetTagAssociations": [
                {
                  "Key": "env",
                  "Value": "prod"
                }
              ]
            },
            "output": {
              "SuccessfulResults": [
                {
                  "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                  "AssociationType": "EC2TAG",
                  "AssociationValue": "env=prod"
                }
              ],
              "UnsuccessfulResults": []
            }
          }
```

### `DisassociateCapacityReservationBillingOwner`

- Cancels a pending request to assign billing of the unused capacity of a Capacity Reservation to a consumer account, or revokes a request that has already been accepted. For more information, see [Billing assignment for shared Amazon EC2 Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/assign-billing.html).
- HTTP: `POST /` with `Action=DisassociateCapacityReservationBillingOwner`
- CLI: `aws ec2 disassociate-capacity-reservation-billing-owner`
- boto3: `disassociate_capacity_reservation_billing_owner` (client `ec2`)
- IAM actions: `ec2:DisassociateCapacityReservationBillingOwner`

Request (`DisassociateCapacityReservationBillingOwnerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation. |
| `UnusedReservationBillingOwnerId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the consumer account to which the request was sent. |

Response (`DisassociateCapacityReservationBillingOwnerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisassociateClientVpnTargetNetwork`

- Disassociates a target network from the specified Client VPN endpoint. When you disassociate the last target network from a Client VPN, the following happens:<br>- The route that was automatically added for the VPC is deleted<br>- All active client connections are terminated<br>- New client connections are disallowed<br>- The Client VPN endpoint's status changes to `pending-associate`
- HTTP: `POST /` with `Action=DisassociateClientVpnTargetNetwork`
- CLI: `aws ec2 disassociate-client-vpn-target-network`
- boto3: `disassociate_client_vpn_target_network` (client `ec2`)
- IAM actions: `ec2:DisassociateClientVpnTargetNetwork`

Request (`DisassociateClientVpnTargetNetworkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint from which to disassociate the target network. |
| `AssociationId` | string | yes |  | The ID of the target network association. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateClientVpnTargetNetworkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationId` | string |  | The ID of the target network association. |
| `Status` | [AssociationStatus](shapes-1.md#associationstatus) |  | The current state of the target network association. |

### `DisassociateEnclaveCertificateIamRole`

- Disassociates an IAM role from an Certificate Manager (ACM) certificate. Disassociating an IAM role from an ACM certificate removes the Amazon S3 object that contains the certificate, certificate chain, and encrypted private key from the Amazon S3 bucket. It also revokes the IAM role's permission to use the KMS key used to encrypt the private key. This effectively revokes the role's permission to use the certificate.
- HTTP: `POST /` with `Action=DisassociateEnclaveCertificateIamRole`
- CLI: `aws ec2 disassociate-enclave-certificate-iam-role`
- boto3: `disassociate_enclave_certificate_iam_role` (client `ec2`)
- IAM actions: `ec2:DisassociateEnclaveCertificateIamRole`

Request (`DisassociateEnclaveCertificateIamRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes |  | The ARN of the ACM certificate from which to disassociate the IAM role. |
| `RoleArn` | string | yes |  | The ARN of the IAM role to disassociate. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateEnclaveCertificateIamRoleResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisassociateIamInstanceProfile`

- Disassociates an IAM instance profile from a running or stopped instance.<br>Use DescribeIamInstanceProfileAssociations to get the association ID.
- HTTP: `POST /` with `Action=DisassociateIamInstanceProfile`
- CLI: `aws ec2 disassociate-iam-instance-profile`
- boto3: `disassociate_iam_instance_profile` (client `ec2`)
- IAM actions: `ec2:DisassociateIamInstanceProfile`

Request (`DisassociateIamInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes |  | The ID of the IAM instance profile association. |

Response (`DisassociateIamInstanceProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IamInstanceProfileAssociation` | [IamInstanceProfileAssociation](shapes-4.md#iaminstanceprofileassociation) |  | Information about the IAM instance profile association. |

Example from the model (`smithy.api#examples` of `DisassociateIamInstanceProfile`, lines 64798-64815 of the model file, verbatim): To disassociate an IAM instance profile

```json
          {
            "title": "To disassociate an IAM instance profile",
            "documentation": "This example disassociates the specified IAM instance profile from an instance.",
            "input": {
              "AssociationId": "iip-assoc-05020b59952902f5f"
            },
            "output": {
              "IamInstanceProfileAssociation": {
                "InstanceId": "i-123456789abcde123",
                "State": "disassociating",
                "AssociationId": "iip-assoc-05020b59952902f5f",
                "IamInstanceProfile": {
                  "Id": "AIPAI5IVIHMFFYY2DKV5Y",
                  "Arn": "arn:aws:iam::123456789012:instance-profile/admin-role"
                }
              }
            }
          }
```

### `DisassociateInstanceEventWindow`

- Disassociates one or more targets from an event window.<br>For more information, see [Define event windows for scheduled events](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisassociateInstanceEventWindow`
- CLI: `aws ec2 disassociate-instance-event-window`
- boto3: `disassociate_instance_event_window` (client `ec2`)
- IAM actions: `ec2:DisassociateInstanceEventWindow`

Request (`DisassociateInstanceEventWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceEventWindowId` | string | yes |  | The ID of the event window. |
| `AssociationTarget` | [InstanceEventWindowDisassociationRequest](shapes-11.md#instanceeventwindowdisassociationrequest) | yes |  | One or more targets to disassociate from the specified event window. |

Response (`DisassociateInstanceEventWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceEventWindow` | [InstanceEventWindow](shapes-15.md#instanceeventwindow) |  | Information about the event window. |

### `DisassociateIpamByoasn`

- Remove the association between your Autonomous System Number (ASN) and your BYOIP CIDR. You may want to use this action to disassociate an ASN from a CIDR or if you want to swap ASNs. For more information, see [Tutorial: Bring your ASN to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoasn.html) in the Amazon VPC IPAM guide.
- HTTP: `POST /` with `Action=DisassociateIpamByoasn`
- CLI: `aws ec2 disassociate-ipam-byoasn`
- boto3: `disassociate_ipam_byoasn` (client `ec2`)
- IAM actions: `ec2:DisassociateIpamByoasn`

Request (`DisassociateIpamByoasnRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Asn` | string | yes |  | A public 2-byte or 4-byte ASN. |
| `Cidr` | string | yes |  | A BYOIP CIDR. |

Response (`DisassociateIpamByoasnResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AsnAssociation` | [AsnAssociation](shapes-1.md#asnassociation) |  | An ASN and BYOIP CIDR association. |

### `DisassociateIpamResourceDiscovery`

- Disassociates a resource discovery from an Amazon VPC IPAM. A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.
- HTTP: `POST /` with `Action=DisassociateIpamResourceDiscovery`
- CLI: `aws ec2 disassociate-ipam-resource-discovery`
- boto3: `disassociate_ipam_resource_discovery` (client `ec2`)
- IAM actions: `ec2:DisassociateIpamResourceDiscovery`

Request (`DisassociateIpamResourceDiscoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamResourceDiscoveryAssociationId` | string | yes |  | A resource discovery association ID. |

Response (`DisassociateIpamResourceDiscoveryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceDiscoveryAssociation` | [IpamResourceDiscoveryAssociation](shapes-11.md#ipamresourcediscoveryassociation) |  | A resource discovery association. |

### `DisassociateKmsKeyId`

- Removes an associated KMS key from an Amazon EBS snapshot. After you disassociate the key, it can no longer be used to access the snapshot's data. The snapshot's original encryption key is unaffected.
- HTTP: `POST /` with `Action=DisassociateKmsKeyId`
- CLI: `aws ec2 disassociate-kms-key-id`
- boto3: `disassociate_kms_key_id` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisassociateKmsKeyIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the Amazon EBS snapshot. |
| `KmsKeyId` | string | yes |  | The ID, alias, or ARN of the associated KMS key to remove from the snapshot. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateKmsKeyIdResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisassociateNatGatewayAddress`

- Disassociates secondary Elastic IP addresses (EIPs) from a public NAT gateway. You cannot disassociate your primary EIP. For more information, see [Edit secondary IP address associations](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html#nat-gateway-edit-secondary) in the Amazon VPC User Guide.<br>While disassociating is in progress, you cannot associate/disassociate additional EIPs while the connections are being drained. You are, however, allowed to delete the NAT gateway.<br>An EIP is released only at the end of MaxDrainDurationSeconds. It stays associated and supports the existing connections but does not support any new connections (new connections are distributed across the remaining associated EIPs). As the existing connections drain out, the EIPs (and the corresponding private IP addresses mapped to them) are released.
- HTTP: `POST /` with `Action=DisassociateNatGatewayAddress`
- CLI: `aws ec2 disassociate-nat-gateway-address`
- boto3: `disassociate_nat_gateway_address` (client `ec2`)
- IAM actions: `ec2:DisassociateNatGatewayAddress`

Request (`DisassociateNatGatewayAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NatGatewayId` | string | yes |  | The ID of the NAT gateway. |
| `AssociationIds` | list<string> | yes |  | The association IDs of EIPs that have been associated with the NAT gateway. |
| `MaxDrainDurationSeconds` | integer | no | range 1..4000 | The maximum amount of time to wait (in seconds) before forcibly releasing the IP addresses if connections are still in progress. Default value is 350 seconds. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateNatGatewayAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NatGatewayId` | string |  | The ID of the NAT gateway. |
| `NatGatewayAddresses` | list<[NatGatewayAddress](shapes-7.md#natgatewayaddress)> |  | Information about the NAT gateway IP addresses. |

### `DisassociateNetworkingFlexCostAllocationPolicy`

- Disassociates a flex cost allocation policy from one or more network resources.
- HTTP: `POST /` with `Action=DisassociateNetworkingFlexCostAllocationPolicy`
- CLI: `aws ec2 disassociate-networking-flex-cost-allocation-policy`
- boto3: `disassociate_networking_flex_cost_allocation_policy` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisassociateNetworkingFlexCostAllocationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyAssociationIds` | list<string> | yes | length 1..100 | The IDs of the policy associations to remove. You can specify up to 100 association IDs. This parameter is required. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateNetworkingFlexCostAllocationPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FcaPolicyDisassociations` | list<string> | length 1..1000 | The IDs of the policy associations that were removed. |
| `FcaPolicyDisassociationFailures` | list<[FlexCostAllocationOperationFailure](shapes-3.md#flexcostallocationoperationfailure)> |  | Information about the policy associations that could not be removed. |

### `DisassociateRouteServer`

- Disassociates a route server from a VPC.<br>A route server association is the connection established between a route server and a VPC.<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DisassociateRouteServer`
- CLI: `aws ec2 disassociate-route-server`
- boto3: `disassociate_route_server` (client `ec2`)
- IAM actions: `ec2:DisassociateRouteServer`

Request (`DisassociateRouteServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server to disassociate. |
| `VpcId` | string | yes |  | The ID of the VPC to disassociate from the route server. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateRouteServerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerAssociation` | [RouteServerAssociation](shapes-9.md#routeserverassociation) |  | Information about the disassociated route server. |

### `DisassociateRouteTable`

- Disassociates a subnet or gateway from a route table.<br>After you perform this action, the subnet no longer uses the routes in the route table. Instead, it uses the routes in the VPC's main route table. For more information about route tables, see [Route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=DisassociateRouteTable`
- CLI: `aws ec2 disassociate-route-table`
- boto3: `disassociate_route_table` (client `ec2`)
- IAM actions: `ec2:DisassociateRouteTable`

Request (`DisassociateRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AssociationId` | string | yes |  | The association ID representing the current association between the route table and subnet or gateway. |

Response: none

Example from the model (`smithy.api#examples` of `DisassociateRouteTable`, lines 65273-65279 of the model file, verbatim): To disassociate a route table

```json
          {
            "title": "To disassociate a route table",
            "documentation": "This example disassociates the specified route table from its associated subnet.",
            "input": {
              "AssociationId": "rtbassoc-781d0d1a"
            }
          }
```

### `DisassociateSecurityGroupVpc`

- Disassociates a security group from a VPC. You cannot disassociate the security group if any Elastic network interfaces in the associated VPC are still associated with the security group. Note that the disassociation is asynchronous and you can check the status of the request with [DescribeSecurityGroupVpcAssociations](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSecurityGroupVpcAssociations.html).
- HTTP: `POST /` with `Action=DisassociateSecurityGroupVpc`
- CLI: `aws ec2 disassociate-security-group-vpc`
- boto3: `disassociate_security_group_vpc` (client `ec2`)
- IAM actions: `ec2:DisassociateSecurityGroupVpc`

Request (`DisassociateSecurityGroupVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes |  | A security group ID. |
| `VpcId` | string | yes |  | A VPC ID. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateSecurityGroupVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [SecurityGroupVpcAssociationState](shapes-10.md#securitygroupvpcassociationstate) |  | The state of the disassociation. |

### `DisassociateSubnetCidrBlock`

- Disassociates a CIDR block from a subnet. Currently, you can disassociate an IPv6 CIDR block only. You must detach or delete all gateways and resources that are associated with the CIDR block before you can disassociate it.
- HTTP: `POST /` with `Action=DisassociateSubnetCidrBlock`
- CLI: `aws ec2 disassociate-subnet-cidr-block`
- boto3: `disassociate_subnet_cidr_block` (client `ec2`)
- IAM actions: `ec2:DisassociateSubnetCidrBlock`

Request (`DisassociateSubnetCidrBlockRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes |  | The association ID for the CIDR block. |

Response (`DisassociateSubnetCidrBlockResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipv6CidrBlockAssociation` | [SubnetIpv6CidrBlockAssociation](shapes-10.md#subnetipv6cidrblockassociation) |  | Information about the IPv6 CIDR block association. |
| `SubnetId` | string |  | The ID of the subnet. |

### `DisassociateTransitGatewayMulticastDomain`

- Disassociates the specified subnets from the transit gateway multicast domain.
- HTTP: `POST /` with `Action=DisassociateTransitGatewayMulticastDomain`
- CLI: `aws ec2 disassociate-transit-gateway-multicast-domain`
- boto3: `disassociate_transit_gateway_multicast_domain` (client `ec2`)
- IAM actions: `ec2:DisassociateTransitGatewayMulticastDomain`

Request (`DisassociateTransitGatewayMulticastDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | yes |  | The ID of the transit gateway multicast domain. |
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `SubnetIds` | list<string> | yes |  | The IDs of the subnets; |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateTransitGatewayMulticastDomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | [TransitGatewayMulticastDomainAssociations](shapes-12.md#transitgatewaymulticastdomainassociations) |  | Information about the association. |

### `DisassociateTransitGatewayPolicyTable`

- Removes the association between an an attachment and a policy table.
- HTTP: `POST /` with `Action=DisassociateTransitGatewayPolicyTable`
- CLI: `aws ec2 disassociate-transit-gateway-policy-table`
- boto3: `disassociate_transit_gateway_policy_table` (client `ec2`)
- IAM actions: `ec2:DisassociateTransitGatewayPolicyTable`

Request (`DisassociateTransitGatewayPolicyTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The ID of the disassociated policy table. |
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway attachment to disassociate from the policy table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateTransitGatewayPolicyTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Association` | [TransitGatewayPolicyTableAssociation](shapes-12.md#transitgatewaypolicytableassociation) |  | Returns details about the transit gateway policy table disassociation. |

### `DisassociateTransitGatewayRouteTable`

- Disassociates a resource attachment from a transit gateway route table.
- HTTP: `POST /` with `Action=DisassociateTransitGatewayRouteTable`
- CLI: `aws ec2 disassociate-transit-gateway-route-table`
- boto3: `disassociate_transit_gateway_route_table` (client `ec2`)
- IAM actions: `ec2:DisassociateTransitGatewayRouteTable`

Request (`DisassociateTransitGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateTransitGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Association` | [TransitGatewayAssociation](shapes-12.md#transitgatewayassociation) |  | Information about the association. |

### `DisassociateTrunkInterface`

- Removes an association between a branch network interface with a trunk network interface.
- HTTP: `POST /` with `Action=DisassociateTrunkInterface`
- CLI: `aws ec2 disassociate-trunk-interface`
- boto3: `disassociate_trunk_interface` (client `ec2`)
- IAM actions: `ec2:DisassociateTrunkInterface`

Request (`DisassociateTrunkInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes |  | The ID of the association |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisassociateTrunkInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds and an error otherwise. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

### `DisassociateVpcCidrBlock`

- Disassociates a CIDR block from a VPC. To disassociate the CIDR block, you must specify its association ID. You can get the association ID by using DescribeVpcs. You must detach or delete all gateways and resources that are associated with the CIDR block before you can disassociate it.<br>You cannot disassociate the CIDR block with which you originally created the VPC (the primary CIDR block).
- HTTP: `POST /` with `Action=DisassociateVpcCidrBlock`
- CLI: `aws ec2 disassociate-vpc-cidr-block`
- boto3: `disassociate_vpc_cidr_block` (client `ec2`)
- IAM actions: `ec2:DisassociateVpcCidrBlock`

Request (`DisassociateVpcCidrBlockRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes |  | The association ID for the CIDR block. |

Response (`DisassociateVpcCidrBlockResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipv6CidrBlockAssociation` | [VpcIpv6CidrBlockAssociation](shapes-15.md#vpcipv6cidrblockassociation) |  | Information about the IPv6 CIDR block association. |
| `CidrBlockAssociation` | [VpcCidrBlockAssociation](shapes-15.md#vpccidrblockassociation) |  | Information about the IPv4 CIDR block association. |
| `VpcId` | string |  | The ID of the VPC. |

### `EnableAddressTransfer`

- Enables Elastic IP address transfer. For more information, see [Transfer Elastic IP addresses](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-eips.html#transfer-EIPs-intro) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=EnableAddressTransfer`
- CLI: `aws ec2 enable-address-transfer`
- boto3: `enable_address_transfer` (client `ec2`)
- IAM actions: `ec2:EnableAddressTransfer`

Request (`EnableAddressTransferRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | yes |  | The allocation ID of an Elastic IP address. |
| `TransferAccountId` | string | yes |  | The ID of the account that you want to transfer the Elastic IP address to. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableAddressTransferResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressTransfer` | [AddressTransfer](shapes-1.md#addresstransfer) |  | An Elastic IP address transfer. |

### `EnableAllowedImagesSettings`

- Enables Allowed AMIs for your account in the specified Amazon Web Services Region. Two values are accepted:<br>- `enabled`: The image criteria in your Allowed AMIs settings are applied. As a result, only AMIs matching these criteria are discoverable and can be used by your account to launch instances.<br>- `audit-mode`: The image criteria in your Allowed AMIs settings are not applied. No restrictions are placed on AMI discoverability or usage. Users in your account can launch instances using any public AMI or AMI shared with your account.<br>The purpose of `audit-mode` is to indicate which AMIs will be affected when Allowed AMIs is `enabled`. In `audit-mode`, each AMI displays either `"ImageAllowed": true` or `"ImageAllowed": false` to indicate whether the AMI will be discoverable and available to users in the account when Allowed AMIs is enabled.<br>Note:<br>The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in your account.<br>For more information, see [Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html) in Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableAllowedImagesSettings`
- CLI: `aws ec2 enable-allowed-images-settings`
- boto3: `enable_allowed_images_settings` (client `ec2`)
- IAM actions: `ec2:EnableAllowedImagesSettings`

Request (`EnableAllowedImagesSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedImagesSettingsState` | [AllowedImagesSettingsEnabledState](shapes-1.md#allowedimagessettingsenabledstate) | yes |  | Specify `enabled` to apply the image criteria specified by the Allowed AMIs settings. Specify `audit-mode` so that you can check which AMIs will be allowed or not allowed by the image criteria. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableAllowedImagesSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AllowedImagesSettingsState` | [AllowedImagesSettingsEnabledState](shapes-1.md#allowedimagessettingsenabledstate) |  | Returns `enabled` or `audit-mode` if the request succeeds; otherwise, it returns an error. |

### `EnableApplicationStatusCheckSuppression`

- Suppresses application status checks for the specified instances. While suppressed, health checks continue to run but do not affect the instance-level application status. The following rules apply:<br>- You can specify a maximum of 100 instance IDs for each request.<br>- Use `DisableApplicationStatusCheckSuppression` to resume normal health check reporting.<br>- If you do not specify `DurationSeconds`, suppression continues indefinitely until you call `DisableApplicationStatusCheckSuppression`.
- HTTP: `POST /` with `Action=EnableApplicationStatusCheckSuppression`
- CLI: `aws ec2 enable-application-status-check-suppression`
- boto3: `enable_application_status_check_suppression` (client `ec2`)
- IAM actions: `ec2:EnableApplicationStatusCheckSuppression`

Request (`EnableApplicationStatusCheckSuppressionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances for which to suppress application status checks. |
| `DurationSeconds` | integer | no |  | The duration, in seconds, for which to suppress application status checks. If omitted, the application status check is suppressed indefinitely until you call `DisableApplicationStatusCheckSuppression`. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableApplicationStatusCheckSuppressionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulResults` | list<[SuccessfulSuppressionResponseObject](shapes-10.md#successfulsuppressionresponseobject)> |  | The instances for which suppression was successfully enabled. |
| `UnsuccessfulResults` | list<[UnsuccessfulSuppressionResponseObject](shapes-13.md#unsuccessfulsuppressionresponseobject)> |  | The instances for which suppression failed to be enabled. |

Example from the model (`smithy.api#examples` of `EnableApplicationStatusCheckSuppression`, lines 67686-67704 of the model file, verbatim): To enable application status check suppression

```json
          {
            "title": "To enable application status check suppression",
            "documentation": "This example suppresses application status check reporting for the specified instance for one hour.",
            "input": {
              "InstanceIds": [
                "i-0123456789abcdef0"
              ],
              "DurationSeconds": 3600
            },
            "output": {
              "SuccessfulResults": [
                {
                  "InstanceId": "i-0123456789abcdef0",
                  "ResumeAt": "2026-05-14T19:30:00.000Z"
                }
              ],
              "UnsuccessfulResults": []
            }
          }
```

### `EnableAwsNetworkPerformanceMetricSubscription`

- Enables Infrastructure Performance subscriptions.
- HTTP: `POST /` with `Action=EnableAwsNetworkPerformanceMetricSubscription`
- CLI: `aws ec2 enable-aws-network-performance-metric-subscription`
- boto3: `enable_aws_network_performance_metric_subscription` (client `ec2`)
- IAM actions: `ec2:EnableAwsNetworkPerformanceMetricSubscription`

Request (`EnableAwsNetworkPerformanceMetricSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | no |  | The source Region (like `us-east-1`) or Availability Zone ID (like `use1-az1`) that the metric subscription is enabled for. If you use Availability Zone IDs, the Source and Destination Availability Zones must be in the same Region. |
| `Destination` | string | no |  | The target Region (like `us-east-2`) or Availability Zone ID (like `use2-az2`) that the metric subscription is enabled for. If you use Availability Zone IDs, the Source and Destination Availability Zones must be in the same Region. |
| `Metric` | [MetricType](shapes-7.md#metrictype) | no |  | The metric used for the enabled subscription. |
| `Statistic` | [StatisticType](shapes-10.md#statistictype) | no |  | The statistic used for the enabled subscription. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableAwsNetworkPerformanceMetricSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Output` | boolean |  | Indicates whether the subscribe action was successful. |

### `EnableCapacityManager`

- Enables EC2 Capacity Manager for your account. This starts data ingestion for your EC2 capacity usage across On-Demand, Spot, and Capacity Reservations. Initial data processing may take several hours to complete.
- HTTP: `POST /` with `Action=EnableCapacityManager`
- CLI: `aws ec2 enable-capacity-manager`
- boto3: `enable_capacity_manager` (client `ec2`)
- IAM actions: `ec2:EnableCapacityManager`

Request (`EnableCapacityManagerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationsAccess` | boolean | no |  | Specifies whether to enable cross-account access for Amazon Web Services Organizations. When enabled, Capacity Manager can aggregate data from all accounts in your organization. Default is false. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`EnableCapacityManagerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerStatus` | [CapacityManagerStatus](shapes-1.md#capacitymanagerstatus) |  | The current status of Capacity Manager after the enable operation. |
| `OrganizationsAccess` | boolean |  | Indicates whether Organizations access is enabled for cross-account data aggregation. |

### `EnableEbsEncryptionByDefault`

- Enables EBS encryption by default for your account in the current Region.<br>After you enable encryption by default, the EBS volumes that you create are always encrypted, either using the default KMS key or the KMS key that you specified when you created each volume. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.<br>Enabling encryption by default has no effect on the encryption status of your existing volumes.<br>After you enable encryption by default, you can no longer launch instances using instance types that do not support encryption. For more information, see [Supported instance types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption-requirements.html#ebs-encryption_supported_instances).
- HTTP: `POST /` with `Action=EnableEbsEncryptionByDefault`
- CLI: `aws ec2 enable-ebs-encryption-by-default`
- boto3: `enable_ebs_encryption_by_default` (client `ec2`)
- IAM actions: `ec2:EnableEbsEncryptionByDefault`

Request (`EnableEbsEncryptionByDefaultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableEbsEncryptionByDefaultResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EbsEncryptionByDefault` | boolean |  | The updated status of encryption by default. |

### `EnableFastLaunch`

- When you enable Windows fast launch for a Windows AMI, images are pre-provisioned, using snapshots to launch instances up to 65% faster. To create the optimized Windows image, Amazon EC2 launches an instance and runs through Sysprep steps, rebooting as required. Then it creates a set of reserved snapshots that are used for subsequent launches. The reserved snapshots are automatically replenished as they are used, depending on your settings for launch frequency.<br>Note:<br>You can only change these settings for Windows AMIs that you own or that have been shared with you.
- HTTP: `POST /` with `Action=EnableFastLaunch`
- CLI: `aws ec2 enable-fast-launch`
- boto3: `enable_fast_launch` (client `ec2`)
- IAM actions: `ec2:EnableFastLaunch`

Request (`EnableFastLaunchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | Specify the ID of the image for which to enable Windows fast launch. |
| `ResourceType` | string | no |  | The type of resource to use for pre-provisioning the AMI for Windows fast launch. Supported values include: `snapshot`, which is the default value. |
| `SnapshotConfiguration` | [FastLaunchSnapshotConfigurationRequest](shapes-3.md#fastlaunchsnapshotconfigurationrequest) | no |  | Configuration settings for creating and managing the snapshots that are used for pre-provisioning the AMI for Windows fast launch. The associated `ResourceType` must be `snapshot`. |
| `LaunchTemplate` | [FastLaunchLaunchTemplateSpecificationRequest](shapes-3.md#fastlaunchlaunchtemplatespecificationrequest) | no |  | The launch template to use when launching Windows instances from pre-provisioned snapshots. Launch template parameters can include either the name or ID of the launch template, but not both. |
| `MaxParallelLaunches` | integer | no |  | The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots for Windows fast launch. Value must be `6` or greater. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableFastLaunchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageId` | string |  | The image ID that identifies the AMI for which Windows fast launch was enabled. |
| `ResourceType` | [FastLaunchResourceType](shapes-3.md#fastlaunchresourcetype) |  | The type of resource that was defined for pre-provisioning the AMI for Windows fast launch. |
| `SnapshotConfiguration` | [FastLaunchSnapshotConfigurationResponse](shapes-3.md#fastlaunchsnapshotconfigurationresponse) |  | Settings to create and manage the pre-provisioned snapshots that Amazon EC2 uses for faster launches from the Windows AMI. This property is returned when the associated `resourceType` is `snapshot`. |
| `LaunchTemplate` | [FastLaunchLaunchTemplateSpecificationResponse](shapes-3.md#fastlaunchlaunchtemplatespecificationresponse) |  | The launch template that is used when launching Windows instances from pre-provisioned snapshots. |
| `MaxParallelLaunches` | integer |  | The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots for Windows fast launch. |
| `OwnerId` | string |  | The owner ID for the AMI for which Windows fast launch was enabled. |
| `State` | [FastLaunchStateCode](shapes-3.md#fastlaunchstatecode) |  | The current state of Windows fast launch for the specified AMI. |
| `StateTransitionReason` | string |  | The reason that the state changed for Windows fast launch for the AMI. |
| `StateTransitionTime` | timestamp |  | The time that the state changed for Windows fast launch for the AMI. |

### `EnableFastSnapshotRestores`

- Enables fast snapshot restores for the specified snapshots in the specified Availability Zones.<br>You get the full benefit of fast snapshot restores after they enter the `enabled` state.<br>For more information, see [Amazon EBS fast snapshot restore](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-fast-snapshot-restore.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=EnableFastSnapshotRestores`
- CLI: `aws ec2 enable-fast-snapshot-restores`
- boto3: `enable_fast_snapshot_restores` (client `ec2`)
- IAM actions: `ec2:EnableFastSnapshotRestores`

Request (`EnableFastSnapshotRestoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | One or more Availability Zones. For example, `us-east-2a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `AvailabilityZoneIds` | list<string> | no |  | One or more Availability Zone IDs. For example, `use2-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `SourceSnapshotIds` | list<string> | yes |  | The IDs of one or more snapshots. For example, `snap-1234567890abcdef0`. You can specify a snapshot that was shared with you from another Amazon Web Services account. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableFastSnapshotRestoresResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[EnableFastSnapshotRestoreSuccessItem](shapes-3.md#enablefastsnapshotrestoresuccessitem)> |  | Information about the snapshots for which fast snapshot restores were successfully enabled. |
| `Unsuccessful` | list<[EnableFastSnapshotRestoreErrorItem](shapes-3.md#enablefastsnapshotrestoreerroritem)> |  | Information about the snapshots for which fast snapshot restores could not be enabled. |

### `EnableImage`

- Re-enables a disabled AMI. The re-enabled AMI is marked as `available` and can be used for instance launches, appears in describe operations, and can be shared. Amazon Web Services accounts, organizations, and Organizational Units that lost access to the AMI when it was disabled do not regain access automatically. Once the AMI is available, it can be shared with them again.<br>Only the AMI owner can re-enable a disabled AMI.<br>For more information, see [Disable an Amazon EC2 AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/disable-an-ami.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableImage`
- CLI: `aws ec2 enable-image`
- boto3: `enable_image` (client `ec2`)
- IAM actions: `ec2:EnableImage`

Request (`EnableImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `EnableImageBlockPublicAccess`

- Enables block public access for AMIs at the account level in the specified Amazon Web Services Region. This prevents the public sharing of your AMIs. However, if you already have public AMIs, they will remain publicly available.<br>The API can take up to 10 minutes to configure this setting. During this time, if you run [GetImageBlockPublicAccessState](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetImageBlockPublicAccessState.html), the response will be `unblocked`. When the API has completed the configuration, the response will be `block-new-sharing`.<br>For more information, see [Block public access to your AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-public-access-to-amis.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableImageBlockPublicAccess`
- CLI: `aws ec2 enable-image-block-public-access`
- boto3: `enable_image_block_public_access` (client `ec2`)
- IAM actions: `ec2:EnableImageBlockPublicAccess`

Request (`EnableImageBlockPublicAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageBlockPublicAccessState` | [ImageBlockPublicAccessEnabledState](shapes-4.md#imageblockpublicaccessenabledstate) | yes |  | Specify `block-new-sharing` to enable block public access for AMIs at the account level in the specified Region. This will block any attempt to publicly share your AMIs in the specified Region. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableImageBlockPublicAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageBlockPublicAccessState` | [ImageBlockPublicAccessEnabledState](shapes-4.md#imageblockpublicaccessenabledstate) |  | Returns `block-new-sharing` if the request succeeds; otherwise, it returns an error. |

### `EnableImageDeprecation`

- Enables deprecation of the specified AMI at the specified date and time.<br>For more information, see [Deprecate an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deprecate.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableImageDeprecation`
- CLI: `aws ec2 enable-image-deprecation`
- boto3: `enable_image_deprecation` (client `ec2`)
- IAM actions: `ec2:EnableImageDeprecation`

Request (`EnableImageDeprecationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DeprecateAt` | timestamp | yes |  | The date and time to deprecate the AMI, in UTC, in the following format: YYYY-MM-DDTHH:MM:SSZ. If you specify a value for seconds, Amazon EC2 rounds the seconds to the nearest minute.<br>You can’t specify a date in the past. The upper limit for `DeprecateAt` is 10 years from now, except for public AMIs, where the upper limit is 2 years from the creation date. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableImageDeprecationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `EnableImageDeregistrationProtection`

- Enables deregistration protection for an AMI. When deregistration protection is enabled, the AMI can't be deregistered.<br>To allow the AMI to be deregistered, you must first disable deregistration protection.<br>For more information, see [Protect an Amazon EC2 AMI from deregistration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deregistration-protection.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableImageDeregistrationProtection`
- CLI: `aws ec2 enable-image-deregistration-protection`
- boto3: `enable_image_deregistration_protection` (client `ec2`)
- IAM actions: `ec2:EnableImageDeregistrationProtection`

Request (`EnableImageDeregistrationProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `WithCooldown` | boolean | no |  | If `true`, enforces deregistration protection for 24 hours after deregistration protection is disabled. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableImageDeregistrationProtectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | string |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `EnableInstanceSqlHaStandbyDetections`

- Enable Amazon EC2 instances running in an SQL Server High Availability cluster for SQL Server High Availability instance standby detection monitoring. Once enabled, Amazon Web Services monitors the metadata for the instances to determine whether they are active or standby nodes in the SQL Server High Availability cluster. If the instances are determined to be standby failover nodes, Amazon Web Services automatically applies SQL Server licensing fee waiver for those instances.<br>To register an instance, it must be running a Windows SQL Server license-included AMI and have the Amazon Web Services Systems Manager agent installed and running. Only Windows Server 2019 and later and SQL Server (Standard and Enterprise editions) 2017 and later are supported. For more information, see [Prerequisites for using SQL Server High Availability instance standby detection](https://docs.aws.amazon.com/sql-server-ec2/latest/userguide/prerequisites-and-requirements.html).
- HTTP: `POST /` with `Action=EnableInstanceSqlHaStandbyDetections`
- CLI: `aws ec2 enable-instance-sql-ha-standby-detections`
- boto3: `enable_instance_sql_ha_standby_detections` (client `ec2`)
- IAM actions: `ec2:EnableInstanceSqlHaStandbyDetections`

Request (`EnableInstanceSqlHaStandbyDetectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes | length 1..30 | The IDs of the instances to enable for SQL Server High Availability standby detection monitoring. |
| `SqlServerCredentials` | string | no | pattern `^(?=.{20,2048}$)arn:aws[a-z-]*:secretsmanager:[a-z0-9-]+:\d{12}:secret:[a-zA-Z0-9/_+=.@-]+$` | The ARN of the Secrets Manager secret containing the SQL Server access credentials. The specified secret must contain valid SQL Server credentials for the specified instances. If not specified, deafult local user credentials will be used by the Amazon Web Services Systems Manager agent. To enable instances with different credentials, you must make separate requests. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableInstanceSqlHaStandbyDetectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[RegisteredInstance](shapes-11.md#registeredinstance)> |  | Information about the instances that were enabled for SQL Server High Availability standby detection monitoring. |

### `EnableIpamInternetRegistryAssociation`

- Enables Resource Public Key Infrastructure (RPKI) on an existing IPAM internet registry association by providing BGP Public Key Infrastructure (BPKI) certificate details. After enabling, you can create Route Origin Authorizations (ROAs) for prefixes registered with the internet registry.
- HTTP: `POST /` with `Action=EnableIpamInternetRegistryAssociation`
- CLI: `aws ec2 enable-ipam-internet-registry-association`
- boto3: `enable_ipam_internet_registry_association` (client `ec2`)
- IAM actions: `ec2:EnableIpamInternetRegistryAssociation`

Request (`EnableIpamInternetRegistryAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association to enable. |
| `RpkiVersion` | string | yes |  | The RPKI version to use from the Parent Response XML. |
| `ServiceUri` | string | yes |  | The RPKI service URI for the publication point from the Parent Response XML. |
| `ChildHandle` | string | yes |  | The child handle for the BPKI certificate hierarchy from the Parent Response XML. |
| `ParentHandle` | string | yes |  | The parent handle for the BPKI certificate hierarchy from the Parent Response XML. |
| `ParentBpkiTa` | string | yes |  | The parent BPKI Trust Anchor certificate in PEM format from the Parent Response XML. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the operation ignores the request, but does not return an error. |

Response (`EnableIpamInternetRegistryAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamInternetRegistryAssociation` | [IpamInternetRegistryAssociation](shapes-11.md#ipaminternetregistryassociation) |  | Information about the enabled internet registry association. |

### `EnableIpamOrganizationAdminAccount`

- Enable an Organizations member account as the IPAM admin account. You cannot select the Organizations management account as the IPAM admin account. For more information, see [Enable integration with Organizations](https://docs.aws.amazon.com/vpc/latest/ipam/enable-integ-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=EnableIpamOrganizationAdminAccount`
- CLI: `aws ec2 enable-ipam-organization-admin-account`
- boto3: `enable_ipam_organization_admin_account` (client `ec2`)
- IAM actions: `ec2:EnableIpamOrganizationAdminAccount`

Request (`EnableIpamOrganizationAdminAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `DelegatedAdminAccountId` | string | yes |  | The Organizations member account ID that you want to enable as the IPAM account. |

Response (`EnableIpamOrganizationAdminAccountResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Success` | boolean |  | The result of enabling the IPAM account. |

### `EnableIpamPolicy`

- Enables an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.<br>For more information, see [Define public IPv4 allocation strategy with IPAM policies](https://docs.aws.amazon.com/vpc/latest/ipam/define-public-ipv4-allocation-strategy-with-ipam-policies.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=EnableIpamPolicy`
- CLI: `aws ec2 enable-ipam-policy`
- boto3: `enable_ipam_policy` (client `ec2`)
- IAM actions: `ec2:EnableIpamPolicy`

Request (`EnableIpamPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPolicyId` | string | yes |  | The ID of the IPAM policy to enable. |
| `OrganizationTargetId` | string | no |  | A target can be an individual Amazon Web Services account or an entity within an Amazon Web Services Organization to which an IPAM policy can be applied.<br>The ID of the Amazon Web Services Organizations target for which to enable the IPAM policy. This parameter is required only when IPAM is integrated with Amazon Web Services Organizations. When IPAM is not integrated with Amazon Web Services Organizations, omit this parameter and the policy will apply to the current account. |

Response (`EnableIpamPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPolicyId` | string |  | The ID of the IPAM policy that was enabled. |

### `EnableReachabilityAnalyzerOrganizationSharing`

- Establishes a trust relationship between Reachability Analyzer and Organizations. This operation must be performed by the management account for the organization.<br>After you establish a trust relationship, a user in the management account or a delegated administrator account can run a cross-account analysis using resources from the member accounts.
- HTTP: `POST /` with `Action=EnableReachabilityAnalyzerOrganizationSharing`
- CLI: `aws ec2 enable-reachability-analyzer-organization-sharing`
- boto3: `enable_reachability_analyzer_organization_sharing` (client `ec2`)
- IAM actions: `ec2:EnableReachabilityAnalyzerOrganizationSharing`

Request (`EnableReachabilityAnalyzerOrganizationSharingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableReachabilityAnalyzerOrganizationSharingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |

### `EnableRouteServerPropagation`

- Defines which route tables the route server can update with routes.<br>When enabled, route server propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route propagation.<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=EnableRouteServerPropagation`
- CLI: `aws ec2 enable-route-server-propagation`
- boto3: `enable_route_server_propagation` (client `ec2`)
- IAM actions: `ec2:EnableRouteServerPropagation`

Request (`EnableRouteServerPropagationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server for which to enable propagation. |
| `RouteTableId` | string | yes |  | The ID of the route table to which route server will propagate routes. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableRouteServerPropagationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerPropagation` | [RouteServerPropagation](shapes-9.md#routeserverpropagation) |  | Information about the enabled route server propagation. |

### `EnableSerialConsoleAccess`

- Enables access to the EC2 serial console of all instances for your account. By default, access to the EC2 serial console is disabled for your account. For more information, see [Manage account access to the EC2 serial console](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configure-access-to-serial-console.html#serial-console-account-access) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableSerialConsoleAccess`
- CLI: `aws ec2 enable-serial-console-access`
- boto3: `enable_serial_console_access` (client `ec2`)
- IAM actions: `ec2:EnableSerialConsoleAccess`

Request (`EnableSerialConsoleAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableSerialConsoleAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SerialConsoleAccessEnabled` | boolean |  | If `true`, access to the EC2 serial console of all instances is enabled for your account. If `false`, access to the EC2 serial console of all instances is disabled for your account. |

### `EnableSnapshotBlockPublicAccess`

- Enables or modifies the block public access for snapshots setting at the account level for the specified Amazon Web Services Region. After you enable block public access for snapshots in a Region, users can no longer request public sharing for snapshots in that Region. Snapshots that are already publicly shared are either treated as private or they remain publicly shared, depending on the State that you specify.<br>Important:<br>Enabling block public access for snapshots in block all sharing mode does not change the permissions for snapshots that are already publicly shared. Instead, it prevents these snapshots from be publicly visible and publicly accessible. Therefore, the attributes for these snapshots still indicate that they are publicly shared, even though they are not publicly available.<br>If you later disable block public access or change the mode to block new sharing, these snapshots will become publicly available again.<br>For more information, see [Block public access for snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/block-public-access-snapshots.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=EnableSnapshotBlockPublicAccess`
- CLI: `aws ec2 enable-snapshot-block-public-access`
- boto3: `enable_snapshot_block_public_access` (client `ec2`)
- IAM actions: `ec2:EnableSnapshotBlockPublicAccess`

Request (`EnableSnapshotBlockPublicAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [SnapshotBlockPublicAccessState](shapes-10.md#snapshotblockpublicaccessstate) | yes |  | The mode in which to enable block public access for snapshots for the Region. Specify one of the following values:<br>- `block-all-sharing` - Prevents all public sharing of snapshots in the Region. Users in the account will no longer be able to request new public sharing. Additionally, snapshots that are already publicly shared are treated as private and they are no longer publicly available.<br>- `block-new-sharing` - Prevents only new public sharing of snapshots in the Region. Users in the account will no longer be able to request new public sharing. However, snapshots that are already publicly shared, remain publicly available.<br>`unblocked` is not a valid value for EnableSnapshotBlockPublicAccess. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableSnapshotBlockPublicAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [SnapshotBlockPublicAccessState](shapes-10.md#snapshotblockpublicaccessstate) |  | The state of block public access for snapshots for the account and Region. Returns either `block-all-sharing` or `block-new-sharing` if the request succeeds. |

### `EnableTransitGatewayRouteTablePropagation`

- Enables the specified attachment to propagate routes to the specified propagation route table.
- HTTP: `POST /` with `Action=EnableTransitGatewayRouteTablePropagation`
- CLI: `aws ec2 enable-transit-gateway-route-table-propagation`
- boto3: `enable_transit_gateway_route_table_propagation` (client `ec2`)
- IAM actions: `ec2:EnableTransitGatewayRouteTablePropagation`

Request (`EnableTransitGatewayRouteTablePropagationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the propagation route table. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TransitGatewayRouteTableAnnouncementId` | string | no |  | The ID of the transit gateway route table announcement. |

Response (`EnableTransitGatewayRouteTablePropagationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Propagation` | [TransitGatewayPropagation](shapes-13.md#transitgatewaypropagation) |  | Information about route propagation. |

### `EnableVgwRoutePropagation`

- Enables a virtual private gateway (VGW) to propagate routes to the specified route table of a VPC.
- HTTP: `POST /` with `Action=EnableVgwRoutePropagation`
- CLI: `aws ec2 enable-vgw-route-propagation`
- boto3: `enable_vgw_route_propagation` (client `ec2`)
- IAM actions: `ec2:EnableVgwRoutePropagation`

Request (`EnableVgwRoutePropagationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayId` | string | yes |  | The ID of the virtual private gateway that is attached to a VPC. The virtual private gateway must be attached to the same VPC that the routing tables are associated with. |
| `RouteTableId` | string | yes |  | The ID of the route table. The routing table must be associated with the same VPC that the virtual private gateway is attached to. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `EnableVgwRoutePropagation`, lines 69098-69105 of the model file, verbatim): To enable route propagation

```json
          {
            "title": "To enable route propagation",
            "documentation": "This example enables the specified virtual private gateway to propagate static routes to the specified route table.",
            "input": {
              "RouteTableId": "rtb-22574640",
              "GatewayId": "vgw-9a4cacf3"
            }
          }
```

### `EnableVolumeIO`

- Enables I/O operations for a volume that had I/O operations disabled because the data on the volume was potentially inconsistent.
- HTTP: `POST /` with `Action=EnableVolumeIO`
- CLI: `aws ec2 enable-volume-io`
- boto3: `enable_volume_io` (client `ec2`)
- IAM actions: `ec2:EnableVolumeIO`

Request (`EnableVolumeIORequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VolumeId` | string | yes |  | The ID of the volume. |

Response: none

Example from the model (`smithy.api#examples` of `EnableVolumeIO`, lines 69151-69157 of the model file, verbatim): To enable I/O for a volume

```json
          {
            "title": "To enable I/O for a volume",
            "documentation": "This example enables I/O on volume ``vol-1234567890abcdef0``.",
            "input": {
              "VolumeId": "vol-1234567890abcdef0"
            }
          }
```

### `EnableVpcClassicLink`

- Note:<br>This action is deprecated.<br>Enables a VPC for ClassicLink. You can then link EC2-Classic instances to your ClassicLink-enabled VPC to allow communication over private IP addresses. You cannot enable your VPC for ClassicLink if any of your VPC route tables have existing routes for address ranges within the `10.0.0.0/8` IP address range, excluding local routes for VPCs in the `10.0.0.0/16` and `10.1.0.0/16` IP address ranges.
- HTTP: `POST /` with `Action=EnableVpcClassicLink`
- CLI: `aws ec2 enable-vpc-classic-link`
- boto3: `enable_vpc_classic_link` (client `ec2`)
- IAM actions: `ec2:EnableVpcClassicLink`

Request (`EnableVpcClassicLinkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcId` | string | yes |  | The ID of the VPC. |

Response (`EnableVpcClassicLinkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `EnableVpcClassicLinkDnsSupport`

- Note:<br>This action is deprecated.<br>Enables a VPC to support DNS hostname resolution for ClassicLink. If enabled, the DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP address when addressed from a linked EC2-Classic instance.<br>You must specify a VPC ID in the request.
- HTTP: `POST /` with `Action=EnableVpcClassicLinkDnsSupport`
- CLI: `aws ec2 enable-vpc-classic-link-dns-support`
- boto3: `enable_vpc_classic_link_dns_support` (client `ec2`)
- IAM actions: `ec2:EnableVpcClassicLinkDnsSupport`

Request (`EnableVpcClassicLinkDnsSupportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no |  | The ID of the VPC. |

Response (`EnableVpcClassicLinkDnsSupportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ExportClientVpnClientCertificateRevocationList`

- Downloads the client certificate revocation list for the specified Client VPN endpoint.
- HTTP: `POST /` with `Action=ExportClientVpnClientCertificateRevocationList`
- CLI: `aws ec2 export-client-vpn-client-certificate-revocation-list`
- boto3: `export_client_vpn_client_certificate_revocation_list` (client `ec2`)
- IAM actions: `ec2:ExportClientVpnClientCertificateRevocationList`

Request (`ExportClientVpnClientCertificateRevocationListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ExportClientVpnClientCertificateRevocationListResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateRevocationList` | string |  | Information about the client certificate revocation list. |
| `Status` | [ClientCertificateRevocationListStatus](shapes-2.md#clientcertificaterevocationliststatus) |  | The current state of the client certificate revocation list. |

### `ExportClientVpnClientConfiguration`

- Downloads the contents of the Client VPN endpoint configuration file for the specified Client VPN endpoint. The Client VPN endpoint configuration file includes the Client VPN endpoint and certificate information clients need to establish a connection with the Client VPN endpoint.
- HTTP: `POST /` with `Action=ExportClientVpnClientConfiguration`
- CLI: `aws ec2 export-client-vpn-client-configuration`
- boto3: `export_client_vpn_client_configuration` (client `ec2`)
- IAM actions: `ec2:ExportClientVpnClientConfiguration`

Request (`ExportClientVpnClientConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ExportClientVpnClientConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientConfiguration` | string |  | The contents of the Client VPN endpoint configuration file. |

### `ExportImage`

- Exports an Amazon Machine Image (AMI) to a VM file. For more information, see [Exporting a VM directly from an Amazon Machine Image (AMI)](https://docs.aws.amazon.com/vm-import/latest/userguide/vmexport_image.html) in the VM Import/Export User Guide.
- HTTP: `POST /` with `Action=ExportImage`
- CLI: `aws ec2 export-image`
- boto3: `export_image` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:ExportImage`

Request (`ExportImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Token to enable idempotency for export image requests. |
| `Description` | string | no |  | A description of the image being exported. The maximum length is 255 characters. |
| `DiskImageFormat` | [DiskImageFormat](shapes-2.md#diskimageformat) | yes |  | The disk image format. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ImageId` | string | yes |  | The ID of the image. |
| `S3ExportLocation` | [ExportTaskS3LocationRequest](shapes-3.md#exporttasks3locationrequest) | yes |  | The Amazon S3 bucket for the destination image. The destination bucket must exist. |
| `RoleName` | string | no |  | The name of the role that grants VM Import/Export permission to export images to your Amazon S3 bucket. If this parameter is not specified, the default role is named 'vmimport'. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the export image task during creation. |

Response (`ExportImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Description` | string |  | A description of the image being exported. |
| `DiskImageFormat` | [DiskImageFormat](shapes-2.md#diskimageformat) |  | The disk image format for the exported image. |
| `ExportImageTaskId` | string |  | The ID of the export image task. |
| `ImageId` | string |  | The ID of the image. |
| `RoleName` | string |  | The name of the role that grants VM Import/Export permission to export images to your Amazon S3 bucket. |
| `Progress` | string |  | The percent complete of the export image task. |
| `S3ExportLocation` | [ExportTaskS3Location](shapes-3.md#exporttasks3location) |  | Information about the destination Amazon S3 bucket. |
| `Status` | string |  | The status of the export image task. The possible values are `active`, `completed`, `deleting`, and `deleted`. |
| `StatusMessage` | string |  | The status message for the export image task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags assigned to the export image task. |

### `ExportTransitGatewayRoutes`

- Exports routes from the specified transit gateway route table to the specified S3 bucket. By default, all routes are exported. Alternatively, you can filter by CIDR range.<br>The routes are saved to the specified bucket in a JSON file. For more information, see [Export route tables to Amazon S3](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html#tgw-export-route-tables) in the Amazon Web Services Transit Gateways Guide.
- HTTP: `POST /` with `Action=ExportTransitGatewayRoutes`
- CLI: `aws ec2 export-transit-gateway-routes`
- boto3: `export_transit_gateway_routes` (client `ec2`)
- IAM actions: `ec2:ExportTransitGatewayRoutes`

Request (`ExportTransitGatewayRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the route table. |
| `Filters` | list<[Filter](shapes-3.md#filter)> | no |  | One or more filters. The possible values are:<br>- `attachment.transit-gateway-attachment-id` - The id of the transit gateway attachment.<br>- `attachment.resource-id` - The resource id of the transit gateway attachment.<br>- `route-search.exact-match` - The exact match of the specified filter.<br>- `route-search.longest-prefix-match` - The longest prefix that matches the route.<br>- `route-search.subnet-of-match` - The routes with a subnet that match the specified CIDR filter.<br>- `route-search.supernet-of-match` - The routes with a CIDR that encompass the CIDR filter. For example, if you have 10.0.1.0/29 and 10.0.1.0/31 routes in your route table and you specify supernet-of-match as 10.0.1.0/30, then the result returns 10.0.1.0/29.<br>- `state` - The state of the route (`active` \| `blackhole`).<br>- `transit-gateway-route-destination-cidr-block` - The CIDR range.<br>- `type` - The type of route (`propagated` \| `static`). |
| `S3Bucket` | string | yes |  | The name of the S3 bucket. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ExportTransitGatewayRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `S3Location` | string |  | The URL of the exported file in Amazon S3. For example, s3://bucket_name/VPCTransitGateway/TransitGatewayRouteTables/file_name. |

### `ExportVerifiedAccessInstanceClientConfiguration`

- Exports the client configuration for a Verified Access instance.
- HTTP: `POST /` with `Action=ExportVerifiedAccessInstanceClientConfiguration`
- CLI: `aws ec2 export-verified-access-instance-client-configuration`
- boto3: `export_verified_access_instance_client_configuration` (client `ec2`)
- IAM actions: `ec2:ExportVerifiedAccessInstanceClientConfiguration`

Request (`ExportVerifiedAccessInstanceClientConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | yes |  | The ID of the Verified Access instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ExportVerifiedAccessInstanceClientConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Version` | string |  | The version. |
| `VerifiedAccessInstanceId` | string |  | The ID of the Verified Access instance. |
| `Region` | string |  | The Region. |
| `DeviceTrustProviders` | list<[DeviceTrustProviderType](shapes-2.md#devicetrustprovidertype)> |  | The device trust providers. |
| `UserTrustProvider` | [VerifiedAccessInstanceUserTrustProviderClientConfiguration](shapes-13.md#verifiedaccessinstanceusertrustproviderclientconfiguration) |  | The user identity trust provider. |
| `OpenVpnConfigurations` | list<[VerifiedAccessInstanceOpenVpnClientConfiguration](shapes-13.md#verifiedaccessinstanceopenvpnclientconfiguration)> |  | The Open VPN configuration. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `DisableVpcClassicLink` says "This action is deprecated.".
- Deprecated: the model description of the operation `DisableVpcClassicLinkDnsSupport` says "This action is deprecated.".
- Deprecated: input members of the operation `DisassociateAddress`: the model description of `PublicIp` says "Deprecated.".
- Deprecated: the model description of the operation `EnableVpcClassicLink` says "This action is deprecated.".
- Deprecated: the model description of the operation `EnableVpcClassicLinkDnsSupport` says "This action is deprecated.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
