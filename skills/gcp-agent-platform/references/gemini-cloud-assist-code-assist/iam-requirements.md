---
source: https://docs.cloud.google.com/cloud-assist/iam-requirements
---

# IAM Requirements for Gemini Cloud Assist

Gemini Cloud Assist has the same IAM permissions as the user querying it, so the needed permissions are often already granted. Grant Gemini Cloud Assist User and Cloud Asset Viewer for general use, plus product roles for the resources a task touches.

## Signature / Usage

Adapted (not in the official docs): added `--condition=None` (Notes).

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=PRINCIPAL --role=roles/geminicloudassist.user --condition=None
```

## Options / Props

### Recommended roles for general usage

| IAM role | Notes |
|---|---|
| Gemini Cloud Assist User (`roles/geminicloudassist.user`) | Permission to use Gemini Cloud Assist: invoking agents, chatting, creating agent artifacts, and sharing artifacts owned by the user. |
| Cloud Asset Viewer (`roles/cloudasset.viewer`) | Lets the user's agent discover the topology of assets relevant to the question (Cloud Asset Inventory manages assets and their metadata). |

### Gemini Cloud Assist roles

| IAM role | Function |
|---|---|
| Gemini Cloud Assist Viewer (`roles/geminicloudassist.viewer`) | View agent artifacts such as investigations or reports, and agent configurations; no permission to invoke or chat with the agent. |
| Gemini Cloud Assist User (`roles/geminicloudassist.user`) | Invoke agents, chat, create agent artifacts, share artifacts owned by the user. |
| Gemini Cloud Assist Editor (`roles/geminicloudassist.editor`) | User permissions plus delete chat topics, delete agent artifacts, and update specific agent configurations. |
| Gemini Cloud Assist Admin (`roles/geminicloudassist.admin`) | Editor permissions plus configure policies (such as enabling proactive agents and data sharing), grant permissions on agents, and share artifacts project-wide. |

### Specific permissions (for custom roles)

| IAM permission | Function |
|---|---|
| `geminicloudassist.agents.invoke` | Sending and receiving messages to Gemini Cloud Assist agents. |
| `cloudaicompanion.topics.create` | Initiating a chat with Gemini Cloud Assist. |
| `cloudaicompanion.geminiGcpEnablementSettings.update` | Configuring the administrator settings for Gemini Cloud Assist. |
| `mcp.tools.call` | Sending and receiving messages to Gemini Cloud Assist agents through MCP. |

### Role recommendations by task

| Task | Relevant Roles |
|---|---|
| Troubleshooting and ensuring reliability and scalability of Google Cloud infrastructure broadly across multiple domains, proactively and interactively | `roles/iam.siteReliabilityEngineer`, `roles/iam.supportUser` |
| Deploying, updating, and exploring Google Cloud infrastructure broadly across multiple domains | `roles/iam.infrastructureAdmin`, `roles/iam.devOps`, `roles/logging.viewer`, `roles/monitoring.viewer`, `roles/cloudtrace.user`, `roles/apptopology.viewer` |
| Exploring, understanding, and troubleshooting your network infrastructure | `roles/iam.networkAdmin`, `roles/logging.viewer`, `roles/monitoring.viewer`, `roles/cloudtrace.user`, `roles/apptopology.viewer` |
| Interacting with and analyzing data through data processing, transformation, and analysis pipelines | `roles/iam.dataScientist`, `roles/logging.viewer`, `roles/monitoring.viewer` |
| Deploying, updating, and troubleshooting databases | `roles/iam.databaseAdmin`, `roles/logging.viewer`, `roles/monitoring.viewer` |
| Understanding and analyzing your application's costs in detail | `roles/cloudhub.operator`, `roles/monitoring.viewer`, `roles/logging.viewer` |
| Browsing and viewing Google Cloud resources, folder hierarchy, logs, security configuration, and key resource metadata | `roles/iam.securityAuditor` |
| Using Gemini Cloud Assist with Storage Insights datasets to understand Cloud Storage usage | `roles/bigquery.jobUser`, `roles/bigquery.dataViewer`, `roles/storageinsights.viewer` |

## Notes

- Permissions required for chat: the chat panel uses a backend resource called a topic. Starting a chat creates a topic and grants you `roles/cloudaicompanion.topicAdmin` on it (includes `cloudaicompanion.topics.update`); the source says this "means a chat is viewable and updatable by only the user who created the topic". That is the topic-level grant: the chat panel page adds that users with `cloudaicompanion.topics.get` on the project (in roles such as Owner, or custom roles) "have access through the API to history created by users within the project, even though this access is not surfaced in the Google Cloud console".
- If an organization custom constraint prevents Gemini Cloud Assist from granting `roles/cloudaicompanion.topicAdmin`, starting a chat fails; ask the administrator to update the custom constraints to allow specific roles to be granted.
- The Investigation Creator role (`roles/geminicloudassist.investigationCreator`) is required for investigations; see the chat panel and investigations pages.
- The MCP configuration page writes the MCP permission as `mcp.googleapis.com/tools.call`; the IAM permission name is `mcp.tools.call`, as on this page and in the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/mcp).
- Snippet taken from https://docs.cloud.google.com/cloud-assist/set-up-gemini
- Adapted from the official docs: added `--condition=None` (an unconditional binding); without it, gcloud 593.0.0 rejects the command in non-interactive mode when the policy has conditions.
- Source: https://docs.cloud.google.com/cloud-assist/iam-requirements (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [set-up-gemini.md](./set-up-gemini.md)
- [chat-panel.md](./chat-panel.md)
- [configure-mcp.md](./configure-mcp.md)
