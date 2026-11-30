---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reset-quota-policy
---

# ResetQuota policy

The ResetQuota policy dynamically modifies the remaining number of requests allowed by a target Quota policy, typically to decrease its current quota count instead of waiting for the counter to reset. For example, if a Quota policy allows 1000 requests per week and a developer reaches the limit by the second day, ResetQuota can subtract 500 from the counter to allow 500 more requests; at the end of the week the Quota policy resets to 1000. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is an *Extensible policy*, so cost or utilization implications depend on your Apigee license.

## Signature / Usage

### Reset the default counter

```xml
<ResetQuota name="resetQuota">
   <Quota name="MyQuotaPolicy">
      <Identifier name="_default">
         <Allow>100</Allow>
      </Identifier>
   </Quota>
</ResetQuota>
```

The target Quota policy used:

```xml
<Quota name="MyQuotaPolicy">
  <Interval>5</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="100"/>
</Quota>
```

### Use a reference

```xml
<ResetQuota name="resetQuota">
   <Quota ref="request.header.quotapolicy">
      <Identifier name="_default">
         <Allow ref="request.header.allowquota" />
      </Identifier>
   </Quota>
</ResetQuota>
```

### Specify the identifier

```xml
<ResetQuota name="resetQuota">
   <Quota name="QuotaPolicy">
      <Identifier ref="request.header.clientId">
         <Allow>100</Allow>
      </Identifier>
   </Quota>
</ResetQuota>
```

The matching target Quota policy:

```xml
<Quota name="QuotaPolicy">
  <Identifier ref="request.header.clientId"/>
  <Interval>5</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="100"/>
</Quota>
```

### Element reference

```xml
<ResetQuota async="false" continueOnError="false" enabled="true" name="Reset-Quota-1">
   <DisplayName>Reset Quota 1</DisplayName>
   <Quota name="quotaName" ref="request.header.quotapolicy">
      <Identifier name="identifierName" ref="request.header.identifier">
         <Class ref="request.header.classIdentifier" />
         <Allow>100</Allow>
      </Identifier>
   </Quota>
</ResetQuota>
```

## Options / Props

### `<ResetQuota>` attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Default | Presence | Type | Description |
|---|---|---|---|---|
| `<DisplayName>` | `name` attribute | Optional | String | Label in the management UI proxy editor. |
| `<Quota>` | N/A | Required | N/A | Identifies the target Quota policy. Attributes `name` (name of the target policy, Optional) and `ref` (flow variable holding the name; if both are given `ref` wins, and if `ref` does not resolve `name` is used). |
| `<Quota>/<Identifier>` | N/A | Required | String | Counter to update. Attributes `name` (counter name in the target policy; `_default` when the target does not use `<Identifier>`) and `ref` (flow variable; wins over `name`, falls back to `name` if unresolved). |
| `<Quota>/<Identifier>/<Allow>` | N/A | Required | Integer | Amount to decrease the quota counter; if not specified the policy does not modify the quota. Attribute `ref`: flow variable holding the change. |
| `<Quota>/<Identifier>/<Class>` | N/A | Optional | N/A | Class whose counter is updated. Attribute `ref`: flow variable holding the quota class. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `policies.resetquota.InvalidRLPolicy` | `500` | The Quota policy named in `<Quota>` is not defined in the API proxy and is not available during the flow. |
| `policies.resetquota.FailedToResolveAllowCountRef` | N/A | The reference to the variable with the allow count in `<Allow>` cannot be resolved. |
| `policies.resetquota.FailedToResolveRLPolicy` | `500` | The variable referenced by `ref` in `<Quota>` cannot be resolved. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidCount` | The count in `<Allow>` is not an integer; deployment of the API proxy fails. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reset-quota-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Apigee and Apigee hybrid. Extensible policy: see https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy#policy-types.
- In the first sample the `<Allow>` value decreases the current quota count (100 more requests for the target policy); the change is discarded when the target Quota policy resets.
- If the target Quota policy specifies `<Identifier>`, give the same value to the `<Identifier>` of ResetQuota to update that counter.
- Policy schemas: https://github.com/apigee/api-platform-samples/tree/master/schemas/policy

## Related

- [quota-policy.md](./quota-policy.md)
- [reference-overview-policy.md](./reference-overview-policy.md)
