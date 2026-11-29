---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/best-practices-costs
---

# Best Practices for Controlling Sensitive Data Protection Costs

Depending on how much data you instruct Sensitive Data Protection to scan, costs can become prohibitively high. This page lists practices to keep inspection and discovery (data profiling) costs down while still scanning the data you intend to.

## Signature / Usage

The source page has no code. The block below is borrowed from "Limit scans to only new content" in the job triggers page: it sets `enable_auto_population_of_timespan_config` in `TimespanConfig`, the flag this page recommends for scanning only data that has changed (the source shows it as a fragment with `...` elisions).

```text
...
  timespan_config {
        enable_auto_population_of_timespan_config: true
      }
...
```

## Notes

- Inspection: use sampling to restrict the number of bytes inspected. For BigQuery tables or Cloud Storage buckets, Sensitive Data Protection can scan a small subset of the dataset; once you find a sample with sensitive data, you can schedule a second, more exhaustive scan of that dataset. See "Limiting the amount of content inspected" (https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage#sampling).
- Inspection: scan only data that has changed. Setting a timespan (`TimespanConfig`, https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectJobConfig#timespanconfig) controls what data to scan based on when it was last modified. With job triggers, set `enable_auto_population_of_timespan_config` in `TimespanConfig` to automatically skip content that was scanned during the last scheduled job. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers#limit_scans_to_only_new_content.
- Inspection: limit scans of files in Cloud Storage to only relevant files with the `CloudStorageRegexFileSet` message, whose regular expression filters include or exclude files or folders in buckets, for example to skip backups, TMP files and static Web content that you know have no sensitive data.
- Discovery (data profiling): run an estimation first to understand the size and shape of the BigQuery data to be profiled. Each estimate provides the approximate table count, data size and profiling cost, and a projection of the monthly growth of your BigQuery data. Estimate for an organization or folder (https://docs.cloud.google.com/sensitive-data-protection/docs/estimate-org-folder) or for a single project (https://docs.cloud.google.com/sensitive-data-protection/docs/estimate-project).
- Discovery (data profiling): add schedules with filters and conditions (https://docs.cloud.google.com/sensitive-data-protection/docs/profile-org-folder#manage-schedules): tables that match your filters are never profiled; profiling is turned off for all tables except those that match your filter; certain tables are profiled only once and never reprofiled; only tables created after a certain date are profiled; or tables are profiled only when they reach a certain age or a minimum row count.
- View costs: export your billing data to BigQuery and visualize it in a tool such as Data Studio, and stream your audit logs (https://docs.cloud.google.com/sensitive-data-protection/docs/audit-logging) to BigQuery to analyze usage patterns such as query costs by user.
- Budget alerts (https://docs.cloud.google.com/billing/docs/how-to/budgets) track how your spend is growing toward a particular amount. Setting a budget does not cap API usage; it only alerts you when your spend amount gets near the specified amount.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers
- Distance: discovery estimates are for BigQuery data; BigQuery itself is in the `gcp-bigquery` skill.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/best-practices-costs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [compute-risk-analysis.md](./compute-risk-analysis.md)
