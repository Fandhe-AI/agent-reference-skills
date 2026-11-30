---
source: https://docs.cloud.google.com/service-infrastructure/docs/manage-consumer-quota
---

# Managing consumer quota with the Service Consumer Management API

How to view and override the quota limits enforced on individual consumers of your service with the Service Consumer Management API (`v1beta1` quota methods, `v1` operations): display quota metrics and limits, apply a producer override, force large decreases, and apply regional or zonal overrides.

## Signature / Usage

### Display service quota

Define the `gcurl` alias:

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

All quota limits on all metrics that apply to a consumer (`SERVICE_NAME` is the name of your service, `PROJECT_ID` the consumer project):

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/services/SERVICE_NAME/projects/PROJECT_ID/consumerQuotaMetrics
```

Example response (metrics defined by the service, each with the limits that apply to this consumer, their values, and any overrides):

```text
{
  "metrics": [
    {
      "name": "services/myservice.appspot.com/projects/consumer-project-id/consumerQuotaMetrics/airport_requests",
      "metric": "airport_requests",
      "displayName": "Airport Requests",
      "consumerQuotaLimits": [
        {
          "name": "services/myservice.appspot.com/projects/consumer-project-id/consumerQuotaMetrics/airport_requests/limits/%2Fmin%2Fproject",
          "metric": "airport_requests",
          "unit": "1/min/{project}",
          "quotaBuckets": [
            {
              "effectiveLimit": "5",
              "defaultLimit": "5",
            }
          ]
        }
      ],
    }
  ]
}
```

Inspect one metric (use its fully qualified `name`, for example `services/myservice.appspot.com/projects/consumer-project-id/consumerQuotaMetrics/airport_requests`):

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/METRIC_NAME
```

Inspect one limit (for example `.../airport_requests/limits/%2Fmin%2Fproject`):

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/LIMIT_NAME
```

### Apply a producer override

The owner or administrator of a service can apply a producer override to a specific limit for a specific consumer, granting a quota increase. Use the limit's `name` as `LIMIT_NAME`. `producerOverrides.create` applies a new override only: it fails if an override with the same dimensions already exists (to change an existing override, see "Update an existing override" and "Create or update in one call" below). To grant unlimited quota on a limit, use `-1` as the override value.

Adapted (not in the official docs): the body is the `V1Beta1QuotaOverride` itself (`{"overrideValue": ...}`) instead of the source's `{"override": {"override_value": ...}}` wrapper.

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/LIMIT_NAME/producerOverrides -d '{"overrideValue": "12345"}'
```

If the call succeeds it returns an operation identifier for the quota change propagating to backend systems:

```json
{
  "name": "operations/quf.92accba3-6530-4fc1-9a95-c1280d48a6b7"
}
```

Check progress with the operation name (`OPERATION_NAME`, the `name` in the response); the operation is finished when the response includes `"done":true`, and failures include error details:

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1/OPERATION_NAME
```

### Update an existing override

List the overrides on the limit; each entry in `overrides` has the override's resource `name` (`OVERRIDE_NAME`) and its current `overrideValue` and `dimensions`:

Adapted (not in the official docs): `producerOverrides.list` from the Discovery document; the source does not show it.

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/LIMIT_NAME/producerOverrides
```

Update the override with `PATCH`. Without `updateMask`, all modifiable fields are updated, so send the override's fields as listed with only `overrideValue` changed (for the override created above, which has no `dimensions`, that is only `overrideValue`):

Adapted (not in the official docs): `producerOverrides.patch` from the Discovery document; the source uses the create call for updates.

```bash
gcurl -X PATCH https://serviceconsumermanagement.googleapis.com/v1beta1/OVERRIDE_NAME -d '{"overrideValue": "23456"}'
```

### Create or update in one call

`importProducerOverrides` creates or updates overrides on one consumer ("upsert"). Each override needs `metric` and `unit`, which are the `metric` and `unit` fields of the limit in the display response above (`METRIC`, `UNIT`); do not set `name`:

Adapted (not in the official docs): `consumerQuotaMetrics.importProducerOverrides` from the Discovery document; the source does not show it.

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/services/SERVICE_NAME/projects/PROJECT_ID/consumerQuotaMetrics:importProducerOverrides -d '{"inlineSource": {"overrides": [{"metric": "METRIC", "unit": "UNIT", "overrideValue": "34567"}]}}'
```

All of these calls return an operation; check it as shown above.

### Force large quota changes

If an override would decrease the enforced quota by more than 10%, the call is rejected as a safety measure; use the force flag to disregard this restriction. `force` is a query parameter of `create`, `patch` and `delete`. For the override created above, which already exists, decrease it with `patch`:

Adapted (not in the official docs): `force=true` is sent as a query parameter of `producerOverrides.patch` instead of in the body of the source's create call, and the body is the `V1Beta1QuotaOverride` itself.

```bash
gcurl -X PATCH "https://serviceconsumermanagement.googleapis.com/v1beta1/OVERRIDE_NAME?force=true" -d '{"overrideValue": "0"}'
```

### Apply regional or zonal quota overrides

Limits enforced per region or per zone have `/{region}` or `/{zone}` in the limit unit. An override on such a limit changes the base quota in every region or zone; to change only one location, use the `dimensions` field. This creates a new override for that region; if one already exists for it, update it with `patch` or `importProducerOverrides`:

Adapted (not in the official docs): the body is the `V1Beta1QuotaOverride` itself instead of the source's `override` wrapper.

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/LIMIT_NAME/producerOverrides -d '{"overrideValue": "135", "dimensions": {"region": "asia-south1"}}'
```

## Options / Props

### Placeholders

| Name | Meaning |
|---|---|
| `SERVICE_NAME` / `PROJECT_ID` | name of your service / the consumer project |
| `METRIC_NAME` / `LIMIT_NAME` | fully qualified `name` of a metric / of a limit from the display response |
| `METRIC` / `UNIT` | `metric` and `unit` fields of the limit from the display response |
| `OVERRIDE_NAME` | `name` of an override from `producerOverrides.list` |
| `OPERATION_NAME` | `name` of the operation returned by a mutating call |

### Request fields

The request body of `producerOverrides.create` and `producerOverrides.patch` is the `V1Beta1QuotaOverride` itself (Discovery document for Service Consumer Management API v1beta1).

| Field / parameter | Location | Description |
|---|---|---|
| `overrideValue` | body | "The overriding quota limit value. Can be any nonnegative integer, or -1 (unlimited quota)." |
| `dimensions` | body | "If this map is nonempty, then this override applies only to specific values for dimensions defined in the limit unit." For example `{"region": "asia-south1"}`. |
| `force` | query of `create` / `patch` / `delete` (deprecated); body field of `importProducerOverrides` | Description of the `create` query parameter: "Whether to force the creation of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request." The source uses it to disregard the check that rejects a decrease of more than 10%. |
| `updateMask` | query of `patch` | "Update only the specified fields. If unset, all modifiable fields will be updated." |
| `inlineSource.overrides` | body of `importProducerOverrides` | "The overrides to create. Each override must have a value for 'metric' and 'unit', to specify which metric and which limit the override should be applied to. The 'name' field of the override does not need to be set; it is ignored." |

## Notes

- Service Consumer Management only displays a project's quota limits, not its quota usage; use the Cloud Monitoring API for quota usage data.
- The example response above is output copied from the source (it contains trailing commas), so it is shown in a `text` fence.
- Overrides change production quota and `-1` removes the limit; try them in a disposable producer and consumer project first. `force=true` with `"overrideValue": "0"` blocks the consumer on that limit.
- Corrected from the official docs: the source sends `{"override": {"override_value": ...}}` and, for the forced change, `"force": true` in the body of the create call. In the Discovery document for Service Consumer Management API v1beta1, `services.consumerQuotaMetrics.limits.producerOverrides.create` takes `"request": {"$ref": "V1Beta1QuotaOverride"}` (fields `adminOverrideAncestor`, `dimensions`, `metric`, `name`, `overrideValue`, `unit`; no `override` wrapper), and `force` is a query parameter marked `"deprecated": true`, with `forceJustification` and `forceOnly` as further deprecated query parameters. `forceOnly` takes `LIMIT_DECREASE_BELOW_USAGE` and `LIMIT_DECREASE_PERCENTAGE_TOO_HIGH` ("Validates that a quota mutation would not cause the consumer's effective limit to decrease by more than 10 percent.").
- Corrected from the official docs: the source says the create call "can be used to apply a new override or update an existing override to a new value". The Discovery description of `producerOverrides.create` says: "Creates a producer override. A producer override is applied by the owner or administrator of a service to increase or decrease the amount of quota a consumer of the service is allowed to use. To create multiple overrides at once, use ImportProducerOverrides instead. If an override with the specified dimensions already exists, this call will fail. To overwrite an existing override if one is already present ("upsert" semantics), use ImportProducerOverrides instead." The page uses `producerOverrides.patch` ("Updates a producer override.") for an existing override and `importProducerOverrides` ("Create or update multiple producer overrides atomically, all on the same consumer, but on many different metrics or limits. The name field in the quota override message should not be set.") for upserts, and the forced decrease patches the override created earlier instead of creating a second one with the same dimensions.
- For programmatic use the source recommends the Service Usage client libraries; the examples use `curl`.
- Boundary: consumer-side quota overrides and the Service Usage API are covered by `gcp-foundation`; this page is the producer-side override path.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/manage-consumer-quota (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [rate-limiting.md](./rate-limiting.md)
- [service-consumer-management-getting-started.md](./service-consumer-management-getting-started.md)
- [polling-operations.md](./polling-operations.md)
