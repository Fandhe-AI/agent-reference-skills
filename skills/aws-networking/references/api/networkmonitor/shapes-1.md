---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json
---

# Amazon CloudWatch Network Monitor data types (networkmonitor)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `networkmonitor`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.networkmonitor#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient access to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AddressFamily

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This operation attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CreateMonitorProbeInput

- Kind: structure
- Creates a monitor probe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceArn` | string | yes | length 20..2048; pattern `^arn:.*$` | The ARN of the subnet. |
| `destination` | string | yes | length 1..255 | The destination IP address. This must be either `IPV4` or `IPV6`. |
| `destinationPort` | integer | no | range 0..65536 | The port associated with the `destination`. This is required only if the `protocol` is `TCP` and must be a number between `1` and `65536`. |
| `protocol` | [Protocol](shapes-1.md#protocol) | yes |  | The protocol used for the network traffic between the `source` and `destination`. This must be either `TCP` or `ICMP`. |
| `packetSize` | integer | no | range 56..8500 | The size of the packets sent between the source and destination. This must be a number between `56` and `8500`. |
| `probeTags` | map<string, string> | no | length 0..200 | The list of key-value pairs created and assigned to the monitor. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MonitorState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `ERROR` |  |
| `DELETING` |  |

### MonitorSummary

- Kind: structure
- Displays summary information about a monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | yes | length 20..512; pattern `^arn:.*$` | The ARN of the monitor. |
| `monitorName` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_-]+$` | The name of the monitor. |
| `state` | [MonitorState](shapes-1.md#monitorstate) | yes |  | The state of the monitor. |
| `aggregationPeriod` | long | no | range 30.. | The time, in seconds, that metrics are collected and sent to Amazon CloudWatch. Valid values are either `30` or `60`. |
| `tags` | map<string, string> | no | length 0..200 | The list of key-value pairs assigned to the monitor. |

### Probe

- Kind: structure
- Describes information about a network monitor probe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `probeId` | string | no | pattern `^probe-[a-z0-9A-Z-]{21,64}$` | The ID of the probe. |
| `probeArn` | string | no | length 20..2048; pattern `^arn:.*$` | The ARN of the probe. |
| `sourceArn` | string | yes | length 20..2048; pattern `^arn:.*$` | The ARN of the probe source subnet. |
| `destination` | string | yes | length 1..255 | The destination for the probe. This should be either an `IPV4` or `IPV6`. |
| `destinationPort` | integer | no | range 0..65536 | The destination port for the probe. This is required only if the `protocol` is `TCP` and must be a number between `1` and `65536`. |
| `protocol` | [Protocol](shapes-1.md#protocol) | yes |  | The network protocol for the destination. This can be either `TCP` or `ICMP`. If the protocol is `TCP`, then `port` is also required. |
| `packetSize` | integer | no | range 56..8500 | The size of the packets traveling between the `source` and `destination`. This must be a number between `56` and |
| `addressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The IPv4 or IPv6 address for the probe. |
| `vpcId` | string | no | pattern `^vpc-[a-zA-Z0-9]{8,32}$` | The ID of the source VPC subnet. |
| `state` | [ProbeState](shapes-1.md#probestate) | no |  | The state of the probe. |
| `createdAt` | timestamp | no |  | The time and date the probe was created. |
| `modifiedAt` | timestamp | no |  | The time and date that the probe was last modified. |
| `tags` | map<string, string> | no | length 0..200 | The list of key-value pairs created and assigned to the probe. |

### ProbeInput

- Kind: structure
- Defines a probe when creating a probe or monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceArn` | string | yes | length 20..2048; pattern `^arn:.*$` | The ARN of the subnet. |
| `destination` | string | yes | length 1..255 | The destination IP address. This must be either `IPV4` or `IPV6`. |
| `destinationPort` | integer | no | range 0..65536 | The port associated with the `destination`. This is required only if the `protocol` is `TCP` and must be a number between `1` and `65536`. |
| `protocol` | [Protocol](shapes-1.md#protocol) | yes |  | The protocol used for the network traffic between the `source` and `destination`. This must be either `TCP` or `ICMP`. |
| `packetSize` | integer | no | range 56..8500 | The size of the packets sent between the source and destination. This must be a number between `56` and `8500`. |
| `tags` | map<string, string> | no | length 0..200 | The list of key-value pairs created and assigned to the monitor. |

### ProbeState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `ERROR` |  |
| `DELETING` |  |
| `DELETED` |  |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `TCP` |  |
| `ICMP` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This request exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- One of the parameters for the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
