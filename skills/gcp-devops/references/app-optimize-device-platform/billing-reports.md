---
source: https://docs.cloud.google.com/developer-device-platform/pricing
---

# Device Run pricing page and billing reports

Developer Device Platform offers a pay-per-minute plan built for developers. This page covers what the official pricing page documents: the `billingReport` object, which shows the billable device time of completed Device Run sessions. The rates are not in the source page: during Preview, it refers to https://cloud.google.com/products/developer-device-platform#pricing and to your Google contact for details.

## Signature / Usage

Describe a completed session with `--full` to view `billingReport` at the session, job, and execution levels:

```bash
gcloud beta device-run sessions describe SESSION_ID \
    --full
```

Without `--full`, only the simplified result table is printed, without `billingReport`. To inspect only the session-level report, add `--format="yaml(sessionReport.billingReport)"`; for JSON output, add `--format=json`.

Output (excerpt; the source shows the complete output):

```yaml
sessionReport:
  billingReport:
    physicalDeviceDuration: 125s
    virtualDeviceDuration: 60s
```

## Options / Props

### `BillingReport` fields

| Field | Type | Description |
|---|---|---|
| `physicalDeviceDuration` | `Duration` string (for example, `"125s"` or `"0s"`) | Output only. Billable physical device time accumulated across all physical devices at that report level. |
| `virtualDeviceDuration` | `Duration` string (for example, `"60s"` or `"0s"`) | Output only. Billable virtual device time accumulated across all virtual devices at that report level. |

### Report levels

| Level | Field | Content |
|---|---|---|
| Execution | `ExecutionReport.billingReport` | Billable device time for a single visible execution attempt (such as a shard or a flaky test retry) |
| Job | `JobReport.billingReport` | Sum across all billed executions in the job |
| Session | `SessionReport.billingReport` | Sum across all jobs in the session |

### How billable device time is calculated

| Rule | Detail |
|---|---|
| Same as Cloud Billing | `billingReport` is calculated in the same way as the device time that Device Run reports to Cloud Billing |
| Minimum billable time | Each allocated device is billed for at least the minimum billable time per execution (the source doesn't state the value) |
| Infrastructure errors | Executions that fail due to an infrastructure error (`result.cause.summary.type` is `INFRA`) aren't billed and report `0s` for both durations. Executions that didn't use a device also report `0s` |
| Visible executions only | Only executions visible in `SessionReport` are billed; internal infrastructure retries hidden from `executionReports` aren't billed |
| Availability | Populated at all three levels once the session reaches `DONE`, unless billing information is unavailable |

### Other ways to read the report

| Method | Behavior |
|---|---|
| REST `v1alpha` `sessions.get`, `sessions.list` | Included in the default `SESSION_VIEW_FULL` view; `SESSION_VIEW_BASIC` omits it |
| REST `v1alpha` `sessions.batchGet` | Always returns full session reports |
| Pub/Sub `SESSION_ENDED` | The JSON `SessionReport` payload includes `billingReport` at all three levels when `sessionConfig.notificationConfig.pubsubTopic` is configured |
| Pub/Sub `JOB_ENDED` | Doesn't include `billingReport`, because it is published before the session completes |

## Notes

- Status: Preview.
- `billingReport` was released in stages around December 9, 2026; sessions that ended before the release took effect don't include it. `SESSION_ENDED` payloads began including it on December 10, 2026. For sessions that ended between those two updates, it is available in API and gcloud CLI reads but not in their Pub/Sub notifications.
- If `billingReport` doesn't appear for a completed session, check the availability dates above, then run `gcloud components update` to update the gcloud CLI.
- Source: https://docs.cloud.google.com/developer-device-platform/pricing (last updated 2026-12-22, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [device-run.md](./device-run.md)
- [smart-sharding.md](./smart-sharding.md)
