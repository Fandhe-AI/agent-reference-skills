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

The owner or administrator of a service can apply a producer override to a specific limit for a specific consumer, granting a quota increase. It can apply a new override or update an existing one. To grant unlimited quota on a limit, use `-1` as the override value.

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/LIMIT_NAME/producerOverrides -d '{"override": {"override_value": "12345"} }'
```

If the call succeeds it returns an operation identifier for the quota change propagating to backend systems:

```json
{
  "name": "operations/quf.92accba3-6530-4fc1-9a95-c1280d48a6b7"
}
```

Check progress with the operation name; the operation is finished when the response includes `"done":true`, and failures include error details:

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1/OPERATION_NAME
```

### Force large quota changes

If an override would decrease the enforced quota by more than 10%, the call is rejected as a safety measure; use the force flag to disregard this restriction:

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/LIMIT_NAME/producerOverrides -d '{"override": {"override_value": "0"}, "force": true}'
```

### Apply regional or zonal quota overrides

Limits enforced per region or per zone have `/{region}` or `/{zone}` in the limit unit. An override on such a limit changes the base quota in every region or zone; to change only one location, use the `dimensions` field:

```bash
gcurl https://serviceconsumermanagement.googleapis.com/v1beta1/LIMIT_NAME/producerOverrides -d '{"override": {"override_value": "135", "dimensions": {"region": "asia-south1"} } }'
```

## Options / Props

The request body of `producerOverrides.create` is the `V1Beta1QuotaOverride` itself (Discovery document for Service Consumer Management API v1beta1); `force` is a query parameter.

| Field / parameter | Location | Description |
|---|---|---|
| `overrideValue` | body | "The overriding quota limit value. Can be any nonnegative integer, or -1 (unlimited quota)." |
| `dimensions` | body | "If this map is nonempty, then this override applies only to specific values for dimensions defined in the limit unit." For example `{"region": "asia-south1"}`. |
| `force` | query (deprecated) | "Whether to force the creation of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request." The source uses it to disregard the check that rejects a decrease of more than 10%. |

## Notes

- Service Consumer Management only displays a project's quota limits, not its quota usage; use the Cloud Monitoring API for quota usage data.
- The example response above is output copied from the source (it contains trailing commas), so it is shown in a `text` fence.
- Overrides change production quota and `-1` removes the limit; try them in a disposable producer and consumer project first. `"force": true` with `"override_value": "0"` blocks the consumer on that limit.
- Suspected error left as written: the examples send `{"override": {"override_value": ...}}` and `"force": true` in the body. In the Discovery document for Service Consumer Management API v1beta1, `services.consumerQuotaMetrics.limits.producerOverrides.create` takes `"request": {"$ref": "V1Beta1QuotaOverride"}` (fields `adminOverrideAncestor`, `dimensions`, `metric`, `name`, `overrideValue`, `unit`; no `override` wrapper), and `force` is a query parameter marked `"deprecated": true` (`?force=true`), with `forceJustification` and `forceOnly` as further deprecated query parameters.
- For programmatic use the source recommends the Service Usage client libraries; the examples use `curl`.
- Boundary: consumer-side quota overrides and the Service Usage API are covered by `gcp-foundation`; this page is the producer-side override path.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/manage-consumer-quota (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [rate-limiting.md](./rate-limiting.md)
- [service-consumer-management-getting-started.md](./service-consumer-management-getting-started.md)
- [polling-operations.md](./polling-operations.md)
