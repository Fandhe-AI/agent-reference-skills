---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json
---

# Elastic Load Balancing data types (elastic-load-balancing-v2) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elastic-load-balancing-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json#L11001-L11014 (shape `UrlRewriteConfig`, lines 11001-11014 of the model file, verbatim):

```json
    "com.amazonaws.elasticloadbalancingv2#UrlRewriteConfig": {
      "type": "structure",
      "members": {
        "Rewrites": {
          "target": "com.amazonaws.elasticloadbalancingv2#RewriteConfigList",
          "traits": {
            "smithy.api#documentation": "<p>The URL rewrite transform to apply to the request. The transform consists of a regular expression to match and a replacement string.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about a URL rewrite transform. This transform matches a pattern in the request URL and replaces it with the specified string.</p>"
      }
    },
```

## Options / Props

### QuicCidEncryption

- Kind: structure
- Describes the QUIC connection ID encryption settings for a target group, including the secret that holds the encryption keys and the status of that secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no | length 1..2048 | The Amazon Resource Name (ARN) of the secret that Elastic Load Balancing manages for you in Secrets Manager. Your targets read their encryption keys from this secret. |
| `SecretStatus` | [QuicCidEncryptionSecretStatusEnum](shapes-2.md#quiccidencryptionsecretstatusenum) | no |  | The status of the secret. The possible values are:<br>- `active` – The secret is available for normal use and rotation.<br>- `impaired` – The load balancer can't rotate the secret. For the cause, see `Reason`. |
| `Reason` | [QuicCidEncryptionSecretReasonEnum](shapes-2.md#quiccidencryptionsecretreasonenum) | no |  | The reason that the secret status is `impaired`. The possible values are:<br>- `Secret.AccessDenied` – Your keys are still readable and your connections are unaffected, but the load balancer can't rotate the secret. Restore access to the secret for Elastic Load Balancing.<br>- `Secret.Deleted` – The secret no longer exists, so your targets can't read keys. If the secret is still in its recovery window, restore it and then set a rotation schedule in Secrets Manager. Otherwise, create a new target group.<br>After you correct the condition, the status stays `impaired` until the next rotation. |

### QuicCidEncryptionSecretReasonEnum

- Kind: enum

| Value | Description |
|---|---|
| `Secret.AccessDenied` |  |
| `Secret.Deleted` |  |

### QuicCidEncryptionSecretStatusEnum

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `impaired` |  |

### Rule

- Kind: structure
- Information about a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | no |  | The Amazon Resource Name (ARN) of the rule. |
| `Priority` | string | no |  | The priority. |
| `Conditions` | list<[RuleCondition](shapes-1.md#rulecondition)> | no |  | The conditions. Each rule can include zero or one of the following conditions: `http-request-method`, `host-header`, `path-pattern`, and `source-ip`, and zero or more of the following conditions: `http-header` and `query-string`. |
| `Actions` | list<[Action](shapes-1.md#action)> | no |  | The actions. Each rule must include exactly one of the following types of actions: `forward`, `redirect`, or `fixed-response`, and it must be the last action to be performed. |
| `IsDefault` | boolean | no |  | Indicates whether this is the default rule. |
| `Transforms` | list<[RuleTransform](shapes-2.md#ruletransform)> | no |  | The transforms for the rule. |

### RuleTransform

- Kind: structure
- Information about a transform to apply to requests that match a rule. Transforms are applied to requests before they are sent to targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [TransformTypeEnum](shapes-1.md#transformtypeenum) | yes |  | The type of transform.<br>- `host-header-rewrite` - Rewrite the host header.<br>- `url-rewrite` - Rewrite the request URL. |
| `HostHeaderRewriteConfig` | [HostHeaderRewriteConfig](shapes-1.md#hostheaderrewriteconfig) | no |  | Information about a host header rewrite transform. This transform modifies the host header in an HTTP request. Specify only when `Type` is `host-header-rewrite`. |
| `UrlRewriteConfig` | [UrlRewriteConfig](shapes-2.md#urlrewriteconfig) | no |  | Information about a URL rewrite transform. This transform modifies the request URL. Specify only when `Type` is `url-rewrite`. |

### TrustStore

- Kind: structure
- Information about a trust store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..32; pattern `^([a-zA-Z0-9]+-)*[a-zA-Z0-9]+$` | The name of the trust store. |
| `TrustStoreArn` | string | no |  | The Amazon Resource Name (ARN) of the trust store. |
| `Status` | [TrustStoreStatus](shapes-2.md#truststorestatus) | no |  | The current status of the trust store. |
| `NumberOfCaCertificates` | integer | no |  | The number of ca certificates in the trust store. |
| `TotalRevokedEntries` | long | no |  | The number of revoked certificates in the trust store. |

### TrustStoreStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |

### UnsupportedProtocolException

- Kind: structure (error, client, HTTP 400)
- The specified protocol is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UrlRewriteConfig

- Kind: structure
- Information about a URL rewrite transform. This transform matches a pattern in the request URL and replaces it with the specified string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rewrites` | list<[RewriteConfig](shapes-1.md#rewriteconfig)> | no |  | The URL rewrite transform to apply to the request. The transform consists of a regular expression to match and a replacement string. |

### ZonalCapacityReservationState

- Kind: structure
- The capacity reservation status for each Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [CapacityReservationStatus](shapes-1.md#capacityreservationstatus) | no |  | The state of the capacity reservation. |
| `AvailabilityZone` | string | no |  | Information about the Availability Zone. |
| `EffectiveCapacityUnits` | double | no |  | The number of effective capacity units. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
