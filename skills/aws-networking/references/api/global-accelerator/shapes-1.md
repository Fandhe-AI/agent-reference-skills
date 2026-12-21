---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json
---

# AWS Global Accelerator data types (global-accelerator)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `global-accelerator`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json#L158-L170 (shape `AcceleratorNotDisabledException`, lines 158-170 of the model file, verbatim):

```json
    "com.amazonaws.globalaccelerator#AcceleratorNotDisabledException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.globalaccelerator#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The accelerator that you specified could not be disabled.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### Accelerator

- Kind: structure
- An accelerator is a complex type that includes one or more listeners that process inbound connections and then direct traffic to one or more endpoint groups, each of which includes endpoints, such as load balancers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the accelerator. |
| `Name` | string | no | length 0..255 | The name of the accelerator. The name must contain only alphanumeric characters or hyphens (-), and must not begin or end with a hyphen. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type that an accelerator supports. For a standard accelerator, the value can be IPV4 or DUAL_STACK. |
| `Enabled` | boolean | no |  | Indicates whether the accelerator is enabled. The value is true or false. The default value is true.<br>If the value is set to true, the accelerator cannot be deleted. If set to false, accelerator can be deleted. |
| `IpSets` | list<[IpSet](shapes-1.md#ipset)> | no |  | The static IP addresses that Global Accelerator associates with the accelerator. |
| `DnsName` | string | no | length 0..255 | The Domain Name System (DNS) name that Global Accelerator creates that points to an accelerator's static IPv4 addresses.<br>The naming convention for the DNS name for an accelerator is the following: A lowercase letter a, followed by a 16-character random hexadecimal string, followed by .awsglobalaccelerator.com. For example: a1234567890abcdef.awsglobalaccelerator.com.<br>If you have a dual-stack accelerator, you also have a second DNS name, `DualStackDnsName`, that points to both the A record and the AAAA record for all four static addresses for the accelerator: two IPv4 addresses and two IPv6 addresses.<br>For more information about the default DNS name, see [Support for DNS addressing in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/dns-addressing-custom-domains.dns-addressing.html) in the Global Accelerator Developer Guide. |
| `Status` | [AcceleratorStatus](shapes-1.md#acceleratorstatus) | no |  | Describes the deployment status of the accelerator. |
| `CreatedTime` | timestamp | no |  | The date and time that the accelerator was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the accelerator was last modified. |
| `DualStackDnsName` | string | no | length 0..255 | The Domain Name System (DNS) name that Global Accelerator creates that points to a dual-stack accelerator's four static IP addresses: two IPv4 addresses and two IPv6 addresses.<br>The naming convention for the dual-stack DNS name is the following: A lowercase letter a, followed by a 16-character random hexadecimal string, followed by .dualstack.awsglobalaccelerator.com. For example: a1234567890abcdef.dualstack.awsglobalaccelerator.com.<br>Note: Global Accelerator also assigns a default DNS name, `DnsName`, to your accelerator that points just to the static IPv4 addresses.<br>For more information, see [Support for DNS addressing in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-accelerators.html#about-accelerators.dns-addressing) in the Global Accelerator Developer Guide. |
| `Events` | list<[AcceleratorEvent](shapes-1.md#acceleratorevent)> | no |  | A history of changes that you make to an accelerator in Global Accelerator. |

### AcceleratorAttributes

- Kind: structure
- Attributes of an accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlowLogsEnabled` | boolean | no |  | Indicates whether flow logs are enabled. The default value is false. If the value is true, `FlowLogsS3Bucket` and `FlowLogsS3Prefix` must be specified.<br>For more information, see [Flow logs](https://docs.aws.amazon.com/global-accelerator/latest/dg/monitoring-global-accelerator.flow-logs.html) in the Global Accelerator Developer Guide. |
| `FlowLogsS3Bucket` | string | no | length 0..255 | The name of the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`. The bucket must exist and have a bucket policy that grants Global Accelerator permission to write to the bucket. |
| `FlowLogsS3Prefix` | string | no | length 0..255 | The prefix for the location in the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`.<br>If you specify slash (/) for the S3 bucket prefix, the log file bucket folder structure will include a double slash (//), like the following:<br>s3-bucket_name//AWSLogs/aws_account_id |

### AcceleratorEvent

- Kind: structure
- A complex type that contains a `Timestamp` value and `Message` for changes that you make to an accelerator in Global Accelerator. Messages stored here provide progress or error information when you update an accelerator from IPv4 to dual-stack, or from dual-stack to IPv4. Global Accelerator stores a maximum of ten event messages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..255 | A string that contains an `Event` message describing changes or errors when you update an accelerator in Global Accelerator from IPv4 to dual-stack, or dual-stack to IPv4. |
| `Timestamp` | timestamp | no |  | A timestamp for when you update an accelerator in Global Accelerator from IPv4 to dual-stack, or dual-stack to IPv4. |

### AcceleratorNotDisabledException

- Kind: structure (error, client, HTTP 400)
- The accelerator that you specified could not be disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AcceleratorNotFoundException

- Kind: structure (error, client, HTTP 404)
- The accelerator that you specified doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AcceleratorStatus

- Kind: enum

| Value | Description |
|---|---|
| `DEPLOYED` |  |
| `IN_PROGRESS` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have access permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AssociatedEndpointGroupFoundException

- Kind: structure (error, client, HTTP 400)
- The listener that you specified has an endpoint group associated with it. You must remove all dependent resources from a listener before you can delete it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AssociatedListenerFoundException

- Kind: structure (error, client, HTTP 400)
- The accelerator that you specified has a listener associated with it. You must remove all dependent resources from an accelerator before you can delete it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Attachment

- Kind: structure
- A cross-account attachment in Global Accelerator. A cross-account attachment specifies the principals who have permission to work with resources in your account, which you also list in the attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the cross-account attachment. |
| `Name` | string | no | length 0..64; pattern `^[\S\s]+$` | The name of the cross-account attachment. |
| `Principals` | list<string> | no |  | The principals included in the cross-account attachment. |
| `Resources` | list<[Resource](shapes-1.md#resource)> | no |  | The resources included in the cross-account attachment. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the cross-account attachment was last modified. |
| `CreatedTime` | timestamp | no |  | The date and time that the cross-account attachment was created. |

### AttachmentNotFoundException

- Kind: structure (error, client, HTTP 404)
- No cross-account attachment was found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ByoipCidr

- Kind: structure
- Information about an IP address range that is provisioned for use with your Amazon Web Services resources through bring your own IP address (BYOIP).<br>The following describes each BYOIP `State` that your IP address range can be in.<br>- PENDING_PROVISIONING — You’ve submitted a request to provision an IP address range but it is not yet provisioned with Global Accelerator.<br>- READY — The address range is provisioned with Global Accelerator and can be advertised.<br>- PENDING_ADVERTISING — You’ve submitted a request for Global Accelerator to advertise an address range but it is not yet being advertised.<br>- ADVERTISING — The address range is being advertised by Global Accelerator.<br>- PENDING_WITHDRAWING — You’ve submitted a request to withdraw an address range from being advertised but it is still being advertised by Global Accelerator.<br>- PENDING_DEPROVISIONING — You’ve submitted a request to deprovision an address range from Global Accelerator but it is still provisioned.<br>- DEPROVISIONED — The address range is deprovisioned from Global Accelerator.<br>- FAILED_PROVISION — The request to provision the address range from Global Accelerator was not successful. Please make sure that you provide all of the correct information, and try again. If the request fails a second time, contact Amazon Web Services support.<br>- FAILED_ADVERTISING — The request for Global Accelerator to advertise the address range was not successful. Please make sure that you provide all of the correct information, and try again. If the request fails a second time, contact Amazon Web Services support.<br>- FAILED_WITHDRAW — The request to withdraw the address range from advertising by Global Accelerator was not successful. Please make sure that you provide all of the correct information, and try again. If the request fails a second time, contact Amazon Web Services support.<br>- FAILED_DEPROVISION — The request to deprovision the address range from Global Accelerator was not successful. Please make sure that you provide all of the correct information, and try again. If the request fails a second time, contact Amazon Web Services support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no | length 0..255 | The address range, in CIDR notation.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |
| `State` | [ByoipCidrState](shapes-1.md#byoipcidrstate) | no |  | The state of the address pool. |
| `Events` | list<[ByoipCidrEvent](shapes-1.md#byoipcidrevent)> | no |  | A history of status changes for an IP address range that you bring to Global Accelerator through bring your own IP address (BYOIP). |

### ByoipCidrEvent

- Kind: structure
- A complex type that contains a `Message` and a `Timestamp` value for changes that you make in the status of an IP address range that you bring to Global Accelerator through bring your own IP address (BYOIP).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..255 | A string that contains an `Event` message describing changes that you make in the status of an IP address range that you bring to Global Accelerator through bring your own IP address (BYOIP). |
| `Timestamp` | timestamp | no |  | A timestamp for when you make a status change for an IP address range that you bring to Global Accelerator through bring your own IP address (BYOIP). |

### ByoipCidrNotFoundException

- Kind: structure (error, client, HTTP 404)
- The CIDR that you specified was not found or is incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ByoipCidrState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_PROVISIONING` |  |
| `READY` |  |
| `PENDING_ADVERTISING` |  |
| `ADVERTISING` |  |
| `PENDING_WITHDRAWING` |  |
| `PENDING_DEPROVISIONING` |  |
| `DEPROVISIONED` |  |
| `FAILED_PROVISION` |  |
| `FAILED_ADVERTISING` |  |
| `FAILED_WITHDRAW` |  |
| `FAILED_DEPROVISION` |  |

### CidrAuthorizationContext

- Kind: structure
- Provides authorization for Amazon to bring a specific IP address range to a specific Amazon Web Services account using bring your own IP addresses (BYOIP).<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..255 | The plain-text authorization message for the prefix and account. |
| `Signature` | string | yes | length 0..255 | The signed authorization message for the prefix and account. |

### ClientAffinity

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `SOURCE_IP` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- You can't use both of those options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CrossAccountResource

- Kind: structure
- An endpoint (Amazon Web Services resource) or an IP address range, in CIDR format, that is listed in a cross-account attachment. A cross-account resource can be added to an accelerator by specified principals, which are also listed in the attachment.<br>For more information, see [Working with cross-account attachments and resources in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/cross-account-resources.html) in the Global Accelerator Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | no | length 0..255 | The endpoint ID for the endpoint that is listed in a cross-account attachment and can be added to an accelerator by specified principals. |
| `Cidr` | string | no | length 0..255 | An IP address range, in CIDR format, that is specified as an Amazon Web Services resource. The address must be provisioned and advertised in Global Accelerator by following the bring your own IP address (BYOIP) process for Global Accelerator.<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |
| `AttachmentArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the cross-account attachment that specifies the resources (endpoints or CIDR range) that can be added to accelerators and principals that have permission to add them. |

### CustomRoutingAccelerator

- Kind: structure
- Attributes of a custom routing accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the custom routing accelerator. |
| `Name` | string | no | length 0..255 | The name of the accelerator. The name must contain only alphanumeric characters or hyphens (-), and must not begin or end with a hyphen. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type that an accelerator supports. For a custom routing accelerator, the value must be IPV4. |
| `Enabled` | boolean | no |  | Indicates whether the accelerator is enabled. The value is true or false. The default value is true.<br>If the value is set to true, the accelerator cannot be deleted. If set to false, accelerator can be deleted. |
| `IpSets` | list<[IpSet](shapes-1.md#ipset)> | no |  | The static IP addresses that Global Accelerator associates with the accelerator. |
| `DnsName` | string | no | length 0..255 | The Domain Name System (DNS) name that Global Accelerator creates that points to an accelerator's static IPv4 addresses.<br>The naming convention for the DNS name is the following: A lowercase letter a, followed by a 16-character random hexadecimal string, followed by .awsglobalaccelerator.com. For example: a1234567890abcdef.awsglobalaccelerator.com.<br>If you have a dual-stack accelerator, you also have a second DNS name, `DualStackDnsName`, that points to both the A record and the AAAA record for all four static addresses for the accelerator: two IPv4 addresses and two IPv6 addresses.<br>For more information about the default DNS name, see [Support for DNS addressing in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/dns-addressing-custom-domains.dns-addressing.html) in the Global Accelerator Developer Guide. |
| `Status` | [CustomRoutingAcceleratorStatus](shapes-1.md#customroutingacceleratorstatus) | no |  | Describes the deployment status of the accelerator. |
| `CreatedTime` | timestamp | no |  | The date and time that the accelerator was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the accelerator was last modified. |

### CustomRoutingAcceleratorAttributes

- Kind: structure
- Attributes of a custom routing accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlowLogsEnabled` | boolean | no |  | Indicates whether flow logs are enabled. The default value is false. If the value is true, `FlowLogsS3Bucket` and `FlowLogsS3Prefix` must be specified.<br>For more information, see [Flow logs](https://docs.aws.amazon.com/global-accelerator/latest/dg/monitoring-global-accelerator.flow-logs.html) in the Global Accelerator Developer Guide. |
| `FlowLogsS3Bucket` | string | no | length 0..255 | The name of the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`. The bucket must exist and have a bucket policy that grants Global Accelerator permission to write to the bucket. |
| `FlowLogsS3Prefix` | string | no | length 0..255 | The prefix for the location in the Amazon S3 bucket for the flow logs. Attribute is required if `FlowLogsEnabled` is `true`.<br>If you specify slash (/) for the S3 bucket prefix, the log file bucket folder structure will include a double slash (//), like the following:<br>DOC-EXAMPLE-BUCKET//AWSLogs/aws_account_id |

### CustomRoutingAcceleratorStatus

- Kind: enum

| Value | Description |
|---|---|
| `DEPLOYED` |  |
| `IN_PROGRESS` |  |

### CustomRoutingDestinationConfiguration

- Kind: structure
- For a custom routing accelerator, sets the port range and protocol for all endpoints (virtual private cloud subnets) in an endpoint group to accept client traffic on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | yes | range 1..65535 | The first port, inclusive, in the range of ports for the endpoint group that is associated with a custom routing accelerator. |
| `ToPort` | integer | yes | range 1..65535 | The last port, inclusive, in the range of ports for the endpoint group that is associated with a custom routing accelerator. |
| `Protocols` | list<[CustomRoutingProtocol](shapes-1.md#customroutingprotocol)> | yes | length 1..2 | The protocol for the endpoint group that is associated with a custom routing accelerator. The protocol can be either TCP or UDP. |

### CustomRoutingDestinationDescription

- Kind: structure
- For a custom routing accelerator, describes the port range and protocol for all endpoints (virtual private cloud subnets) in an endpoint group to accept client traffic on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no | range 1..65535 | The first port, inclusive, in the range of ports for the endpoint group that is associated with a custom routing accelerator. |
| `ToPort` | integer | no | range 1..65535 | The last port, inclusive, in the range of ports for the endpoint group that is associated with a custom routing accelerator. |
| `Protocols` | list<[Protocol](shapes-1.md#protocol)> | no |  | The protocol for the endpoint group that is associated with a custom routing accelerator. The protocol can be either TCP or UDP. |

### CustomRoutingDestinationTrafficState

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### CustomRoutingEndpointConfiguration

- Kind: structure
- The list of endpoint objects. For custom routing, this is a list of virtual private cloud (VPC) subnet IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | no | length 0..255 | An ID for the endpoint. For custom routing accelerators, this is the virtual private cloud (VPC) subnet ID. |
| `AttachmentArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the cross-account attachment that specifies the endpoints (resources) that can be added to accelerators and principals that have permission to add the endpoints. |

### CustomRoutingEndpointDescription

- Kind: structure
- A complex type for an endpoint for a custom routing accelerator. Each endpoint group can include one or more endpoints, which are virtual private cloud (VPC) subnets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | no | length 0..255 | An ID for the endpoint. For custom routing accelerators, this is the virtual private cloud (VPC) subnet ID. |

### CustomRoutingEndpointGroup

- Kind: structure
- A complex type for the endpoint group for a custom routing accelerator. An Amazon Web Services Region can have only one endpoint group for a specific listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |
| `EndpointGroupRegion` | string | no | length 0..255 | The Amazon Web Services Region where the endpoint group is located. |
| `DestinationDescriptions` | list<[CustomRoutingDestinationDescription](shapes-1.md#customroutingdestinationdescription)> | no |  | For a custom routing accelerator, describes the port range and protocol for all endpoints (virtual private cloud subnets) in an endpoint group to accept client traffic on. |
| `EndpointDescriptions` | list<[CustomRoutingEndpointDescription](shapes-1.md#customroutingendpointdescription)> | no |  | For a custom routing accelerator, describes the endpoints (virtual private cloud subnets) in an endpoint group to accept client traffic on. |

### CustomRoutingListener

- Kind: structure
- A complex type for a listener for a custom routing accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the listener. |
| `PortRanges` | list<[PortRange](shapes-1.md#portrange)> | no | length 1..10 | The port range to support for connections from clients to your accelerator.<br>Separately, you set port ranges for endpoints. For more information, see [About endpoints for custom routing accelerators](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-endpoints.html). |

### CustomRoutingProtocol

- Kind: enum

| Value | Description |
|---|---|
| `TCP` |  |
| `UDP` |  |

### DestinationPortMapping

- Kind: structure
- The port mappings for a specified endpoint IP address (destination).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the custom routing accelerator that you have port mappings for. |
| `AcceleratorSocketAddresses` | list<[SocketAddress](shapes-1.md#socketaddress)> | no |  | The IP address/port combinations (sockets) that map to a given destination socket address. |
| `EndpointGroupArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |
| `EndpointId` | string | no | length 0..255 | The ID for the virtual private cloud (VPC) subnet. |
| `EndpointGroupRegion` | string | no | length 0..255 | The Amazon Web Services Region for the endpoint group. |
| `DestinationSocketAddress` | [SocketAddress](shapes-1.md#socketaddress) | no |  | The endpoint IP address/port combination for traffic received on the accelerator socket address. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type that an accelerator supports. For a custom routing accelerator, the value must be IPV4. |
| `DestinationTrafficState` | [CustomRoutingDestinationTrafficState](shapes-1.md#customroutingdestinationtrafficstate) | no |  | Indicates whether or not a port mapping destination can receive traffic. The value is either ALLOW, if traffic is allowed to the destination, or DENY, if traffic is not allowed to the destination. |

### EndpointAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- The endpoint that you specified already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EndpointConfiguration

- Kind: structure
- A complex type for endpoints. A resource must be valid and active when you add it as an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | no | length 0..255 | An ID for the endpoint. If the endpoint is a Network Load Balancer or Application Load Balancer, this is the Amazon Resource Name (ARN) of the resource. If the endpoint is an Elastic IP address, this is the Elastic IP address allocation ID. For Amazon EC2 instances, this is the EC2 instance ID. A resource must be valid and active when you add it as an endpoint.<br>For cross-account endpoints, this must be the ARN of the resource. |
| `Weight` | integer | no | range 0..255 | The weight associated with the endpoint. When you add weights to endpoints, you configure Global Accelerator to route traffic based on proportions that you specify. For example, you might specify endpoint weights of 4, 5, 5, and 6 (sum=20). The result is that 4/20 of your traffic, on average, is routed to the first endpoint, 5/20 is routed both to the second and third endpoints, and 6/20 is routed to the last endpoint. For more information, see [Endpoint weights](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints-endpoint-weights.html) in the Global Accelerator Developer Guide. |
| `ClientIPPreservationEnabled` | boolean | no |  | Indicates whether client IP address preservation is enabled for an endpoint. The value is true or false. The default value is true for Application Load Balancer endpoints.<br>If the value is set to true, the client's IP address is preserved in packets that arrive at the endpoint. For Amazon EC2 instance and Network Load Balancer endpoints, the client IP address is the source address in the IP header of the packet. For Application Load Balancer endpoints, because the Application Load Balancer terminates the incoming TCP connection, the client IP address is available in the `X-Forwarded-For` request header.<br>Client IP address preservation is supported in all Amazon Web Services Regions where Global Accelerator is supported, for endpoints that are Application Load Balancers, Amazon EC2 instances, and Network Load Balancers with security groups. This includes Network Load Balancers that have TLS listeners.<br>For more information, see [Preserve client IP addresses in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/preserve-client-ip-address.html) in the Global Accelerator Developer Guide. |
| `AttachmentArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the cross-account attachment that specifies the endpoints (resources) that can be added to accelerators and principals that have permission to add the endpoints. |

### EndpointDescription

- Kind: structure
- A complex type for an endpoint. Each endpoint group can include one or more endpoints, such as load balancers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | no | length 0..255 | An ID for the endpoint. If the endpoint is a Network Load Balancer or Application Load Balancer, this is the Amazon Resource Name (ARN) of the resource. If the endpoint is an Elastic IP address, this is the Elastic IP address allocation ID. For Amazon EC2 instances, this is the EC2 instance ID.<br>An Application Load Balancer can be either internal or internet-facing. |
| `Weight` | integer | no | range 0..255 | The weight associated with the endpoint. When you add weights to endpoints, you configure Global Accelerator to route traffic based on proportions that you specify. For example, you might specify endpoint weights of 4, 5, 5, and 6 (sum=20). The result is that 4/20 of your traffic, on average, is routed to the first endpoint, 5/20 is routed both to the second and third endpoints, and 6/20 is routed to the last endpoint. For more information, see [Endpoint weights](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints-endpoint-weights.html) in the Global Accelerator Developer Guide. |
| `HealthState` | [HealthState](shapes-1.md#healthstate) | no |  | The health status of the endpoint. |
| `HealthReason` | string | no | length 0..255 | Returns a null result. |
| `ClientIPPreservationEnabled` | boolean | no |  | Indicates whether client IP address preservation is enabled for an endpoint. The value is true or false. The default value is true for Application Load Balancers endpoints.<br>If the value is set to true, the client's IP address is preserved in packets that arrive at the endpoint. For Amazon EC2 instance and Network Load Balancer endpoints, the client IP address is the source address in the IP header of the packet. For Application Load Balancer endpoints, because the Application Load Balancer terminates the incoming TCP connection, the client IP address is available in the `X-Forwarded-For` request header.<br>Client IP address preservation is supported in all Amazon Web Services Regions where Global Accelerator is supported, for endpoints that are Application Load Balancers, Amazon EC2 instances, and Network Load Balancers with security groups. This includes Network Load Balancers that have TLS listeners.<br>For more information, see [Preserve client IP addresses in Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/preserve-client-ip-address.html) in the Global Accelerator Developer Guide. |

### EndpointGroup

- Kind: structure
- A complex type for the endpoint group. An Amazon Web Services Region can have only one endpoint group for a specific listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointGroupArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |
| `EndpointGroupRegion` | string | no | length 0..255 | The Amazon Web Services Region where the endpoint group is located. |
| `EndpointDescriptions` | list<[EndpointDescription](shapes-1.md#endpointdescription)> | no |  | The list of endpoint objects. |
| `TrafficDialPercentage` | float | no | range 0..100 | The percentage of traffic to send to an Amazon Web Services Region. Additional traffic is distributed to other endpoint groups for this listener.<br>Use this action to increase (dial up) or decrease (dial down) traffic to a specific Region. The percentage is applied to the traffic that would otherwise have been routed to the Region based on optimal routing.<br>The default value is 100. |
| `HealthCheckPort` | integer | no | range 1..65535 | The port that Global Accelerator uses to perform health checks on endpoints that are part of this endpoint group.<br>The default port is the port for the listener that this endpoint group is associated with. If the listener port is a list, Global Accelerator uses the first specified port in the list of ports. |
| `HealthCheckProtocol` | [HealthCheckProtocol](shapes-1.md#healthcheckprotocol) | no |  | The protocol that Global Accelerator uses to perform health checks on endpoints that are part of this endpoint group. The default value is TCP. |
| `HealthCheckPath` | string | no | length 0..255; pattern `^/[-a-zA-Z0-9@:%_\\+.~#?&/=]*$` | If the protocol is HTTP/S, then this value provides the ping path that Global Accelerator uses for the destination on the endpoints for health checks. The default is slash (/). |
| `HealthCheckIntervalSeconds` | integer | no | range 10..30 | The time—10 seconds or 30 seconds—between health checks for each endpoint. The default value is 30. |
| `ThresholdCount` | integer | no | range 1..10 | The number of consecutive health checks required to set the state of a healthy endpoint to unhealthy, or to set an unhealthy endpoint to healthy. The default value is 3. |
| `PortOverrides` | list<[PortOverride](shapes-1.md#portoverride)> | no | length 0..10 | Allows you to override the destination ports used to route traffic to an endpoint. Using a port override lets you map a list of external destination ports (that your users send traffic to) to a list of internal destination ports that you want an application endpoint to receive traffic on. |

### EndpointGroupAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- The endpoint group that you specified already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EndpointGroupNotFoundException

- Kind: structure (error, client, HTTP 404)
- The endpoint group that you specified doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EndpointIdentifier

- Kind: structure
- A complex type for an endpoint. Specifies information about the endpoint to remove from the endpoint group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | yes | length 0..255 | An ID for the endpoint. If the endpoint is a Network Load Balancer or Application Load Balancer, this is the Amazon Resource Name (ARN) of the resource. If the endpoint is an Elastic IP address, this is the Elastic IP address allocation ID. For Amazon EC2 instances, this is the EC2 instance ID.<br>An Application Load Balancer can be either internal or internet-facing. |
| `ClientIPPreservationEnabled` | boolean | no |  | Indicates whether client IP address preservation is enabled for an endpoint. The value is true or false.<br>If the value is set to true, the client's IP address is preserved in packets that arrive at the endpoint. For Amazon EC2 instance and Network Load Balancer endpoints, the client IP address is the source address in the IP header of the packet. For Application Load Balancer endpoints, because the Application Load Balancer terminates the incoming TCP connection, the client IP address is available in the `X-Forwarded-For` request header. |

### EndpointNotFoundException

- Kind: structure (error, client, HTTP 404)
- The endpoint that you specified doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### HealthCheckProtocol

- Kind: enum

| Value | Description |
|---|---|
| `TCP` |  |
| `HTTP` |  |
| `HTTPS` |  |

### HealthState

- Kind: enum

| Value | Description |
|---|---|
| `INITIAL` |  |
| `HEALTHY` |  |
| `UNHEALTHY` |  |

### IncorrectCidrStateException

- Kind: structure (error, client, HTTP 404)
- The CIDR that you specified is not valid for this action. For example, the state of the CIDR might be incorrect for this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalServiceErrorException

- Kind: structure (error, server, HTTP 500)
- There was an internal error for Global Accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidArgumentException

- Kind: structure (error, client, HTTP 400)
- An argument that you specified is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- There isn't another item to return.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidPortRangeException

- Kind: structure (error, client, HTTP 400)
- The port numbers that you specified are not valid numbers or are not unique for this accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IpAddressDetail

- Kind: structure
- Detailed information for the IP addresses assigned to the Global Accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | no | length 0..45 | The static IP address. |
| `NetworkZone` | string | no | length 0..24 | The network zone that the specified IP address is located on. |

### IpAddressFamily

- Kind: enum

| Value | Description |
|---|---|
| `IPv4` |  |
| `IPv6` |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUAL_STACK` |  |

### IpSet

- Kind: structure
- A complex type for the set of IP addresses for an accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpFamily` | string | no | length 0..255; deprecated: IpFamily has been replaced by IpAddressFamily | IpFamily is deprecated and has been replaced by IpAddressFamily. |
| `IpAddresses` | list<string> | no | length 0..2 | The array of IP addresses in the IP address set. An IP address set can have a maximum of two IP addresses. |
| `IpAddressFamily` | [IpAddressFamily](shapes-1.md#ipaddressfamily) | no |  | The types of IP addresses included in this IP set. |
| `IpAddressDetails` | list<[IpAddressDetail](shapes-1.md#ipaddressdetail)> | no | length 0..2 | The array of IP addresses in the IP address set, with detailed information about the IP addresses. An IP address set can have a maximum of two IP addresses. |

### LimitExceededException

- Kind: structure (error, client, HTTP 403)
- Processing your request would cause you to exceed an Global Accelerator limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Listener

- Kind: structure
- A complex type for a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the listener. |
| `PortRanges` | list<[PortRange](shapes-1.md#portrange)> | no | length 1..10 | The list of port ranges for the connections from clients to the accelerator. |
| `Protocol` | [Protocol](shapes-1.md#protocol) | no |  | The protocol for the connections from clients to the accelerator. |
| `ClientAffinity` | [ClientAffinity](shapes-1.md#clientaffinity) | no |  | Client affinity lets you direct all requests from a user to the same endpoint, if you have stateful applications, regardless of the port and protocol of the client request. Client affinity gives you control over whether to always route each client to the same specific endpoint.<br>Global Accelerator uses a consistent-flow hashing algorithm to choose the optimal endpoint for a connection. If client affinity is `NONE`, Global Accelerator uses the "five-tuple" (5-tuple) properties—source IP address, source port, destination IP address, destination port, and protocol—to select the hash value, and then chooses the best endpoint. However, with this setting, if someone uses different ports to connect to Global Accelerator, their connections might not be always routed to the same endpoint because the hash value changes.<br>If you want a given client to always be routed to the same endpoint, set client affinity to `SOURCE_IP` instead. When you use the `SOURCE_IP` setting, Global Accelerator uses the "two-tuple" (2-tuple) properties— source (client) IP address and destination IP address—to select the hash value.<br>The default value is `NONE`. |

### ListenerNotFoundException

- Kind: structure (error, client, HTTP 404)
- The listener that you specified doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PortMapping

- Kind: structure
- Returns the ports and associated IP addresses and ports of Amazon EC2 instances in your virtual private cloud (VPC) subnets. Custom routing is a port mapping protocol in Global Accelerator that statically associates port ranges with VPC subnets, which allows Global Accelerator to route to specific instances and ports within one or more subnets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorPort` | integer | no | range 1..65535 | The accelerator port. |
| `EndpointGroupArn` | string | no | length 0..255 | The Amazon Resource Name (ARN) of the endpoint group. |
| `EndpointId` | string | no | length 0..255 | The ID of the virtual private cloud (VPC) subnet. |
| `DestinationSocketAddress` | [SocketAddress](shapes-1.md#socketaddress) | no |  | The EC2 instance IP address and port number in the virtual private cloud (VPC) subnet. |
| `Protocols` | list<[CustomRoutingProtocol](shapes-1.md#customroutingprotocol)> | no | length 1..2 | The protocols supported by the endpoint group. |
| `DestinationTrafficState` | [CustomRoutingDestinationTrafficState](shapes-1.md#customroutingdestinationtrafficstate) | no |  | Indicates whether or not a port mapping destination can receive traffic. The value is either ALLOW, if traffic is allowed to the destination, or DENY, if traffic is not allowed to the destination. |

### PortOverride

- Kind: structure
- Override specific listener ports used to route traffic to endpoints that are part of an endpoint group. For example, you can create a port override in which the listener receives user traffic on ports 80 and 443, but your accelerator routes that traffic to ports 1080 and 1443, respectively, on the endpoints.<br>For more information, see [Overriding listener ports](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoint-groups-port-override.html) in the Global Accelerator Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerPort` | integer | no | range 1..65535 | The listener port that you want to map to a specific endpoint port. This is the port that user traffic arrives to the Global Accelerator on. |
| `EndpointPort` | integer | no | range 1..65535 | The endpoint port that you want a listener port to be mapped to. This is the port on the endpoint, such as the Application Load Balancer or Amazon EC2 instance. |

### PortRange

- Kind: structure
- A complex type for a range of ports for a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no | range 1..65535 | The first port in the range of ports, inclusive. |
| `ToPort` | integer | no | range 1..65535 | The last port in the range of ports, inclusive. |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `TCP` |  |
| `UDP` |  |

### Resource

- Kind: structure
- A resource is one of the following: the ARN for an Amazon Web Services resource that is supported by Global Accelerator to be added as an endpoint, or a CIDR range that specifies a bring your own IP (BYOIP) address pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | no | length 0..255; model default `""` | The endpoint ID for the endpoint that is specified as a Amazon Web Services resource.<br>An endpoint ID for the cross-account feature is the ARN of an Amazon Web Services resource, such as a Network Load Balancer, that Global Accelerator supports as an endpoint for an accelerator. |
| `Cidr` | string | no | length 0..255 | An IP address range, in CIDR format, that is specified as a resource. The address must be provisioned and advertised in Global Accelerator by following the bring your own IP address (BYOIP) process for Global Accelerator<br>For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the Global Accelerator Developer Guide. |
| `Region` | string | no | length 0..255 | The Amazon Web Services Region where a shared endpoint resource is located. |

### SocketAddress

- Kind: structure
- An IP address/port combination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | no | length 0..255 | The IP address for the socket address. |
| `Port` | integer | no | range 1..65535 | The port for the socket address. |

### Tag

- Kind: structure
- A complex type that contains a `Tag` key and `Tag` value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A string that contains a `Tag` key. |
| `Value` | string | yes | length 0..256 | A string that contains a `Tag` value. |

### TransactionInProgressException

- Kind: structure (error, client, HTTP 409)
- There's already a transaction in progress. Another transaction can't be processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `IpSet`: `IpFamily` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IpFamily has been replaced by IpAddressFamily").

## Related

- [README](README.md)
