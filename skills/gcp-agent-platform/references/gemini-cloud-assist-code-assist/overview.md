---
source: https://docs.cloud.google.com/cloud-assist/overview
---

# Gemini Cloud Assist Overview

Gemini Cloud Assist is a Preview, multi-agent assistant for designing, deploying, troubleshooting and optimizing Google Cloud workloads. It uses your project ID and organization ID, the Google Cloud console page you are viewing (page context awareness) and session memory as context. Some features are available to all Google Cloud users and others only to Gemini Code Assist Enterprise users.

## Signature / Usage

### Enable the API

Caution (from https://docs.cloud.google.com/cloud-assist/set-up-gemini): Gemini Cloud Assist can store data in any Google Cloud data center globally. You shouldn't enable the Gemini Cloud Assist API for projects that have data residency or [customer-managed encryption key](https://docs.cloud.google.com/kms/docs/cmek) requirements.

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the API is enabled in the intended project, not the one of the current gcloud configuration.

```bash
gcloud services enable geminicloudassist.googleapis.com --project=PROJECT_ID
```

Setup details (project and folder, IAM roles) are on the set-up page.

## Options / Props

### Design and build

| Feature | All Google Cloud users | Code Assist Enterprise |
|---|---|---|
| Natural language design (Application Design Center) | Yes | Yes |
| Infrastructure as code (gcloud, `kubectl` manifests, Terraform; simulate generated policies in chat) | Yes | Yes |
| Identity and Access Management (select roles, understand or generate policies) | Yes | Yes |
| Google Cloud console chat (Firebase products Q&A with project context) | Yes | Yes |

### Support and troubleshoot

| Feature | All Google Cloud users | Code Assist Enterprise |
|---|---|---|
| Investigations (AI-driven root-cause analysis from logs, errors or prompts) |   | Yes |
| Proactive alert investigations (Cloud Alerting policies trigger Gemini Cloud Assist) |   | Yes |
| Support handoff (investigation results into a support case) |   | If enrolled in a support package |
| AI-powered support (primary entry point for support) |   | If enrolled in a support package |
| Database and analytics troubleshooting (Cloud SQL for PostgreSQL, Cloud SQL for MySQL, AlloyDB for PostgreSQL, BigQuery, Managed Service for Apache Spark, Spanner) | Yes | Yes |
| Application code troubleshooting (for example Cloud Run, from infrastructure signals to application code) |   | Yes |
| Artifact Analysis (questions about vulnerabilities) | Yes | Yes |
| Artifact Registry (list repositories and container images in Docker-format repositories) | Yes | Yes |
| Security worker (triage and remediate Security Command Center findings) | Yes | Yes |
| Developer Connect insights (Preview) |   | Yes |
| Google Cloud Observability (metrics, logs, alerts, errors in natural language) | Yes | Yes |
| Firebase troubleshooting assistance |   | Yes |

### Optimize

| Feature | All Google Cloud users | Code Assist Enterprise |
|---|---|---|
| Cost optimization for applications, SKUs, products, resources, and workloads (extends Cloud Hub Optimization and Cost Explorer) | Yes | Yes |
| Cost optimization in FinOps Hub | Yes | Yes |
| Proactive cost anomaly analysis (runs once a day when an anomaly is detected in a project) |   | Yes |
| Database optimization | Yes | Yes |
| Flow analyzer (Network Intelligence Center) | Yes | Yes |
| Storage Insights | Yes | Yes |

### Core platform capabilities

| Feature | All Google Cloud users | Code Assist Enterprise |
|---|---|---|
| Agentic reasoning (iteratively invokes tools such as Cloud APIs and Kubernetes APIs) | Yes | Yes |
| User-guided multiturn agent | Yes | Yes |
| Agent identity (dedicated service account when operating proactively in the background, audit-logged) |   | Yes |
| MCP support (invoke agents from third-party client agents, Gemini CLI, Claude Code) | Yes | Yes |
| Custom instructions (persistent system instructions set by administrators and users) | Yes | Yes |

### Where to interact

| Where | All Google Cloud users | Code Assist Enterprise |
|---|---|---|
| Cloud Assist panel (Google Cloud console and Cloud Mobile App) | Yes | Yes |
| Google Cloud console quick prompts | Yes | Yes |
| Cloud Hub | Yes | Yes |
| Database Center | Yes | Yes |
| Application Design Center |   | Yes |
| Investigations (console, Cloud Mobile App, command-line interface, IDEs) |   | Yes |
| Third-party integrations (Slack, WhatsApp, ServiceNow) | Yes | Yes |

## Notes

- Preview offering: subject to the Pre-GA Offering Terms of the Google Cloud Specific Service Terms and the terms for the Gemini for Google Cloud Trusted Tester Program.
- Gemini for Google Cloud products can generate output that seems plausible but is factually incorrect; validate all output before use.
- Deprecated: "As of the deprecation date, creating, running, and editing investigations are only available to users with a Premium Support contract or who have requested access through their account team." (deprecation date April 10, 2026; https://docs.cloud.google.com/cloud-assist/deprecations/features, retrieved 2026-11-21). The Investigations and proactive alert investigation rows above are subject to this.
- Gemini Code Assist Standard and Enterprise can no longer be purchased by new customers from October 9, 2026 (see the sunset page).
- Snippet taken from https://docs.cloud.google.com/cloud-assist/set-up-gemini
- Pricing: https://cloud.google.com/products/gemini/pricing
- Corrected from the official docs: `set-up-gemini` first shows `gcloud services enable` with no `--project`, using the project of the current gcloud configuration; `--project` is a gcloud-wide flag of the command (gcloud 593.0.0 help).
- Source: https://docs.cloud.google.com/cloud-assist/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [set-up-gemini.md](./set-up-gemini.md)
- [iam-requirements.md](./iam-requirements.md)
- [chat-panel.md](./chat-panel.md)
- [investigations.md](./investigations.md)
- [configure-mcp.md](./configure-mcp.md)
- [custom-instructions.md](./custom-instructions.md)
- [code-assist-overview.md](./code-assist-overview.md)
