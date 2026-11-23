---
source: https://docs.cloud.google.com/cloud-assist/investigations
---

# Gemini Cloud Assist Investigations

Gemini Cloud Assist investigations (Preview) perform root-cause analysis (RCA) across infrastructure and applications, producing ranked observations, probable root causes (hypotheses) and recommended next steps.

## Signature / Usage

Adapted (not in the official docs): added `--project=PROJECT_ID` (Notes).

```bash
gcloud beta gemini cloud-assist investigations list --project=PROJECT_ID
```

The command lists existing investigations (beta; the location defaults to `global`).

## Options / Props

### Supported Google Cloud products

| Product |
|---|
| App Hub |
| Cloud SQL |
| Cloud Storage |
| Compute Engine |
| Google Kubernetes Engine |
| Cloud Networking |
| Cloud Run |
| Managed Service for Apache Spark on Compute Engine |
| Managed Service for Apache Spark |
| Pub/Sub |
| BigQuery |
| Bigtable |
| Managed Service for Apache Airflow |
| Dataflow |
| Spanner |
| Memorystore for Redis |
| Identity and Access Management |
| Cloud Quotas |

## Notes

- Entry points: the Investigations page (**Create**); Logs Explorer (**Investigate** on logs of supported resources with severity "Warning" or higher, pre-populating the log message, start time and resources); Cloud Monitoring alerting (**Investigate** for alerts that have a resource label, pre-populating title, description, start time and resources); the Gemini Cloud Assist chat panel (**Create investigation**, or **More actions** > **New investigation**); Cloud Hub (**Create investigation** on the **Health & troubleshooting** page, scoped to a project or application); product pages (for example GKE workloads with alerts, failed Managed Service for Apache Spark batches, failed Airflow tasks in Managed Service for Apache Airflow); the Google Cloud mobile app (**Observability** tab > **Investigations**).
- Investigation Creator (`roles/geminicloudassist.investigationCreator`) is required to create investigations (see the chat panel page).
- Deprecated: "As of the deprecation date, creating, running, and editing investigations are only available to users with a Premium Support contract or who have requested access through their account team." (deprecation date April 10, 2026; https://docs.cloud.google.com/cloud-assist/deprecations/features, retrieved 2026-11-21). Results of investigations run before April 10, 2026 remain available in the console.
- Scope: an investigation diagnoses issues within a single Google Cloud project or a single App Hub application. Project-level results are stored in the project; application-level investigations are created in the App Hub management project of a folder configured for application management and analyze resources across the application's projects. Applications created in a host project or single-project boundary are not supported.
- Authentication: each investigation uses an OAuth 2.0 token with scope `API_CLOUD_PLATFORM`, limited to the access of the user or service account that runs it, and never used for mutating data.
- The creating account is automatically granted `roles/geminicloudassist.investigationOwner` on that investigation.
- Data residency: investigation resources (annotations, observations) can be stored in any Google Cloud data center; do not investigate data subject to residency or jurisdictional regulatory compliance.
- Not every resource within a supported product is supported; confirm that the resources you specified appear in the output observations. Re-running an investigation can give slightly different results; verify that the reported time range is accurate.
- Feedback: configure prompt and response sharing (by default Google Cloud does not examine inputs or outputs), or use Thumbs Up / Thumbs Down in an investigation (records only that rating).
- A support package lets you transfer an investigation into a support case with the Request support button.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/beta/gemini/cloud-assist/investigations/list (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/cloud-assist/investigations (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `gcloud beta gemini cloud-assist investigations list` help example has no `--project`, so it acts on the active gcloud configuration's project; the example names `--project=PROJECT_ID`.

## Related

- [chat-panel.md](./chat-panel.md)
- [iam-requirements.md](./iam-requirements.md)
- [overview.md](./overview.md)
