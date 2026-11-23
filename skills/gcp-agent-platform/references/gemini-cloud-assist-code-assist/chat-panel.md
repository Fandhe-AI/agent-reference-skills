---
source: https://docs.cloud.google.com/cloud-assist/chat-panel
---

# Gemini Cloud Assist Chat Panel

The Cloud Assist panel (Preview) in the Google Cloud console takes natural language prompts and returns explanations, suggested actions and guided workflows. Open it from the console toolbar with "Open or close Gemini Cloud Assist chat" after Gemini Cloud Assist is set up for the project.

## Signature / Usage

### Before you begin

Caution (from https://docs.cloud.google.com/cloud-assist/set-up-gemini): Gemini Cloud Assist can store data in any Google Cloud data center globally. You shouldn't enable the Gemini Cloud Assist API for projects that have data residency or [customer-managed encryption key](https://docs.cloud.google.com/kms/docs/cmek) requirements.

From the source: "Verify that Gemini Cloud Assist is set up for your Google Cloud project". Snippet taken from https://docs.cloud.google.com/cloud-assist/set-up-gemini (enabling the Gemini Cloud Assist API):

```bash
gcloud services enable geminicloudassist.googleapis.com --project PROJECT_ID
```

### Example prompts

```text
Create a gcloud command to give the developer Google group
access to view my Google Cloud project.
```

Follow-up prompt (conversation history is used as context):

```text
Change that to editor access.
```

### Prompt categories from the source

- Product knowledge: `What is the difference between Cloud Run and Cloud Functions?`
- Resources and recent changes: `List all config changes in the last 24 hours.`
- Performance: `Which of my VMs have the highest utilization?`
- Databases: `Show me all databases running on Postgres.`
- Design: `Help me create a three tier web application for a new CMS system`
- Incidents: `Is there something going on with Google Cloud? I'm seeing issues with my project.`
- Recommendations: `Which of my VMs are idle?`
- Costs: `Show me the top 5 resources that cost me the most last month.`

## Notes

- Prerequisites per use case: resource performance needs the Cloud Monitoring API and the Monitoring Viewer role (`roles/monitoring.viewer`); Storage Insights prompts about buckets and objects need a Storage Intelligence subscription and the Storage Insights Viewer role (`roles/storageinsights.viewer`); BigQuery datasets and jobs need the BigQuery API and the BigQuery Data Viewer (`roles/bigquery.dataViewer`) and BigQuery Job User (`roles/bigquery.jobUser`) roles; investigations need a Premium Support contract or access requested through the account team, and the Investigation Creator role (`roles/geminicloudassist.investigationCreator`); Google Cloud incidents need the Service Health API and the Service Health Viewer role (`roles/servicehealth.viewer`); recommendations need the Recommender API and the Recommender Viewer role (`roles/recommender.viewer`); cost analysis needs the App Optimize API (`appoptimize.googleapis.com`) and the Cloud Hub Operator role (`roles/cloudhub.operator`).
- Conversations older than 180 days are automatically deleted. Page context sharing is on by default and can be turned off from **More actions**.
- Folder-level products supported in chat: Application Design Center, App Hub, Cloud Asset Inventory, Cloud Hub, Cloud Monitoring and Logs Explorer.
- Deprecated: "As of the deprecation date, creating, running, and editing investigations are only available to users with a Premium Support contract or who have requested access through their account team." (deprecation date April 10, 2026; https://docs.cloud.google.com/cloud-assist/deprecations/features, retrieved 2026-11-21). The "Create investigation" button in chat is subject to this.
- Limitations: chat generally does not provide service pricing or cost data (except via the App Optimize cost analysis); use pricing pages or FinOps hub. The first prompt can take several minutes to set up a query environment; retry if it fails.
- Chat responses to resource questions include an equivalent query you can run to verify the results.
- Folder-level use: assistance is limited to applications related to the folder for supported products, and application management must be enabled on the folder; for other products select a project.
- Data residency: conversations can be stored in any Google Cloud data center; do not enter information subject to residency or jurisdictional regulatory compliance.
- Users with `cloudaicompanion.topics.get` on a project (for example Owner) can read history created by other project users through the API, though the console does not surface this.
- Validate all output; Gemini for Google Cloud can produce plausible but incorrect output.
- The source also shows Console click-paths for opening the panel, chat history management and page context sharing.
- Snippet taken from https://docs.cloud.google.com/cloud-assist/set-up-gemini (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/cloud-assist/chat-panel (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [set-up-gemini.md](./set-up-gemini.md)
- [investigations.md](./investigations.md)
- [iam-requirements.md](./iam-requirements.md)
- [custom-instructions.md](./custom-instructions.md)
