---
source: https://docs.cloud.google.com/cloud-assist/configure-mcp
---

# Configure MCP for Gemini Cloud Assist

Model Context Protocol (MCP) exposes Gemini Cloud Assist and Application Design Center agentic capabilities to third-party tools such as Antigravity, Gemini CLI and Cursor. The Gemini Cloud Assist MCP tools use the agents-as-tools pattern: each tool call starts an agent that makes its own Google Cloud calls.

## Signature / Usage

Important (from the source): Integrating Gemini Cloud Assist with third-party tools using MCP is in private preview. To request access, contact your Google Cloud account team.

### Enable the MCP service

Caution (from set-up-gemini.md): "You shouldn't enable the Gemini Cloud Assist API for projects that have data residency or customer-managed encryption key requirements."

Adapted (not in the official docs): replaces the source's removed command and adds `designcenter.googleapis.com` (Notes).

```bash
gcloud services enable geminicloudassist.googleapis.com designcenter.googleapis.com --project=PROJECT_ID
```

### Authenticate with Application Default Credentials

```bash
gcloud auth application-default login
```

### Antigravity (`mcp_config.json`, uses ADC)

```json
{
  "mcpServers": {
    "gemini_cloud_assist": {
      "serverUrl": "https://geminicloudassist.googleapis.com/mcp",
      "headers": {},
      "authProviderType": "google_credentials"
    },
    "application_design_center": {
      "serverUrl": "https://designcenter.googleapis.com/mcp",
      "headers": {},
      "authProviderType": "google_credentials"
    }
  }
}
```

### Cursor (static OAuth, credentials from environment variables)

```json
{
  "mcpServers": {
    "gemini_cloud_assist": {
      "url": "https://geminicloudassist.googleapis.com/mcp",
      "auth": {
        "CLIENT_ID": "${env:OAUTH_CLIENT_ID}",
        "CLIENT_SECRET": "${env:OAUTH_CLIENT_SECRET}",
        "scopes": ["https://www.googleapis.com/auth/cloud-platform"]
      }
    },
    "application_design_center": {
      "url": "https://designcenter.googleapis.com/mcp",
      "auth": {
        "CLIENT_ID": "${env:OAUTH_CLIENT_ID}",
        "CLIENT_SECRET": "${env:OAUTH_CLIENT_SECRET}",
        "scopes": ["https://www.googleapis.com/auth/cloud-platform"]
      }
    }
  }
}
```

### Gemini CLI

Install as an extension: review commit `d225f7b` (release `v0.8.0`), then install it from a local checkout. Gemini CLI asks you to confirm the install and to trust the folder:

Adapted (not in the official docs): the source runs `gemini extensions install https://github.com/GoogleCloudPlatform/gemini-cloud-assist-mcp`, which installs whichever GitHub release is latest at install time; this form installs one fixed commit (Notes).

```bash
git clone https://github.com/GoogleCloudPlatform/gemini-cloud-assist-mcp &&
git -C gemini-cloud-assist-mcp checkout --detach d225f7b9d6ecfeff8b918b610946cbb9c68aed77 &&
gemini extensions install ./gemini-cloud-assist-mcp
```

Or add to `~/.gemini/settings.json` (user scope) or `.gemini/settings.json` (workspace scope):

```json
{
  "mcpServers": {
    "gemini_cloud_assist": {
      "httpUrl": "https://geminicloudassist.googleapis.com/mcp",
      "authProviderType": "google_credentials",
      "oauth": {
        "scopes": ["https://www.googleapis.com/auth/cloud-platform"]
      },
      "timeout": 600000
    },
    "application_design_center": {
      "httpUrl": "https://designcenter.googleapis.com/mcp",
      "authProviderType": "google_credentials",
      "oauth": {
        "scopes": ["https://www.googleapis.com/auth/cloud-platform"]
      },
      "timeout": 600000
    }
  }
}
```

Skill file layout for Gemini CLI:

```text
.gemini/
└── skills/
    ├── design-and-deploy/
    │   └── SKILL.md
    └── google-gemini-cloud-assist/
        └── SKILL.md
```

### Example `manage_application` request from the recommended skill (read-only get)

```json
{
  "project": "my-project",
  "location": "us-central1",
  "spaceId": "my-space",
  "applicationId": "my-app",
  "operation": "APPLICATION_OPERATION_GET"
}
```

## Options / Props

### Gemini Cloud Assist MCP tools (server `https://geminicloudassist.googleapis.com/mcp`)

| Tool | Purpose |
|---|---|
| `ask_cloud_assist` | Primary interface for Google Cloud assistance and the Gemini Cloud Assist agent; encompasses the other tools |
| `design_infra` | Design and architect infrastructure; works with App Design Center MCP server tools |
| `investigate_issue` | Troubleshooting, quick or deeper through an Investigation resource |
| `invoke_operation` | Create, update and delete resources; functional only when Agent Actions are enabled; "Write operations in Gemini Cloud Assist can only be executed through the invocation of this tool." (Notes) |
| `optimize_costs` | Analyze, track and optimize costs; spending breakdowns and idle or underutilized resources |

### App Design Center MCP tools (server `https://designcenter.googleapis.com/mcp`)

| Tool | Purpose |
|---|---|
| `setup_adc` | One-time initialization of the App Design Center environment |
| `manage_application` | Deploy a verified design or get the status and details of an existing deployment |
| `manage_application_template` | Save the design as a template, export Terraform files, or update the design |
| `assess_best_practices` | Security and configuration audit of a design before deployment against Security Command Center frameworks |
| `list_application_templates` | List available application designs |

## Notes

- Adapted from the official docs: the source's step "Enable the MCP service in your project" uses `gcloud beta services mcp enable geminicloudassist.googleapis.com --project=PROJECT_ID` (outdated). Release notes (https://docs.cloud.google.com/sdk/docs/release-notes): 581.0.0 removed it, "as MCP enablement is no longer required"; 579.0.0 (`api-registry mcp enable`) "enabling the underlying service is sufficient"; 563.0.0 (`services mcp enable`) "only perform service enablement". `[beta] services mcp` is invalid in 593.0.0. `designcenter` is added for the examples' MCP server; the source step and release notes do not name it.
- Required permission: `mcp.tools.call` (the name in the IAM roles and permissions reference, https://docs.cloud.google.com/iam/docs/roles-permissions/mcp, and on the IAM requirements page), included in roles such as `roles/geminicloudassist.user`, `roles/geminicloudassist.editor` and `roles/geminicloudassist.admin`. This source page writes it `mcp.googleapis.com/tools.call`, which is not the IAM permission name.
- OAuth redirect URIs for client tools: ChatGPT `https://chatgpt.com/connector_platform_oauth_redirect` (origin `https://chatgpt.com`); Claude.ai, Claude Code and Claude Desktop `https://claude.ai/api/mcp/auth_callback`; Cursor web `https://www.cursor.com/agents/mcp/oauth/callback`; Cursor desktop `http://localhost:8787/callback`; Gemini Enterprise `https://vertexaisearch.cloud.google.com/oauth-redirect`.
- Recommended skill routing in the source's `SKILL.md`: `design_infra` commands are `manage_app_design`, `generate_terraform`, `generate_gcloud`, `generate_bigquery`, `generate_kubernetes_yaml` and `debug_deployment`; `invoke_operation` operation types are `GKE_APPLY` (raw YAML manifests) and `GKE_PATCH` (JSON patches), with `userQuery` as a stringified JSON object holding `operation_type` and `gke_apply` or `gke_patch` details; every Gemini Cloud Assist tool returns a `contextId` to pass on later turns.
- Preview terms apply (Pre-GA Offering Terms).
- Do not treat these MCP tools as stable APIs or configure them through procedural API clients; tool names and parameters may be renamed, redefined, removed or added. The capabilities stay stable but the invocation interface changes.
- Adapted from the official docs: Gemini CLI 0.70.0 installs a GitHub URL with no `--ref` from the latest release (`fetchReleaseFromGithub`, https://github.com/google-gemini/gemini-cli/blob/v0.70.0/packages/cli/src/config/extensions/github.ts), which was `v0.8.0` (`d225f7b`) on 2026-11-23. `main` (`07c3c8c`) has no root `gemini-extension.json`; its guide installs `plugins/cloud-operator`, a different extension with the `autocloud` server (https://github.com/GoogleCloudPlatform/gemini-cloud-assist-mcp/blob/07c3c8c1a52449ed5ef428ade99269864db2e852/plugins/cloud-operator/README.md). To use another commit, replace the SHA with one that has that root file.
- Creating an OAuth 2.0 client needs `oauthconfig.clients.create`, which `roles/geminicloudassist.user` normally lacks; for third-party clients that need OAuth credentials (Claude, ChatGPT, Cursor) the source recommends that an administrator creates one shared client ID and secret per client tool. Treat client secrets like passwords; the secret can be copied only once. Keep secrets in environment variables as the Cursor block does.
- Gemini Enterprise is an organization-wide configuration: an administrator registers both MCP servers once as custom MCP server data stores (Gemini Enterprise > Data stores > Custom MCP Server, entering the OAuth client ID and secret). This is distinct from Integration Connectors (`gcp-integration`); the Gemini Enterprise side is covered by `gcp-agent-search`.
- The source says Codex Enterprise uses the same `mcp_config.json` block as Antigravity (`serverUrl`, `authProviderType: "google_credentials"`). The Codex docs describe MCP servers only as `[mcp_servers.<name>]` tables in `config.toml` (`url`, `bearer_token_env_var`, `oauth`; https://learn.chatgpt.com/docs/extend/mcp, the `openai-codex` skill) and mention neither `mcp_config.json` nor `google_credentials`, so how Codex authenticates to these servers is not settled (not in the official docs). The skills described here (`SKILL.md` for Gemini Cloud Assist and App Design Center) are Google's agent skills for these MCP tools; Claude Code and Claude.ai connectors configured here only connect to Google's MCP servers (Claude Code's own MCP settings are in `anthropic-claude-code-extend`).
- Using `invoke_operation` through a client agent can mutate Google Cloud resources (for example GKE apply and patch); the recommended skill asks the user to confirm before applying YAML. The source's write-path sentence is about Gemini Cloud Assist; it does not make `invoke_operation` the only tool to exclude. From the source descriptions: `ask_cloud_assist` "encompasses the functionality of the other MCP tools"; `design_infra` works with App Design Center tools to "deploy and remediate issues"; `investigate_issue` can troubleshoot "through an Investigation resource"; on the App Design Center server, `setup_adc` "Initializes the App Design Center environment", `manage_application` is used "to deploy a verified design", and `manage_application_template` "to save the design as an App Design Center template ... or update the design".
- The source also shows Console and client UI steps for ChatGPT, Claude.ai, Claude Code, Claude Desktop, Cursor and Gemini Enterprise, and two full `SKILL.md` texts (Design and deploy infrastructure, Operate on Google Cloud) whose workflow phases (design, best-practices assessment, deploy, troubleshoot up to 5 retries, verify) are not reproduced.
- Source: https://docs.cloud.google.com/cloud-assist/configure-mcp (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [overview.md](./overview.md)
- [iam-requirements.md](./iam-requirements.md)
- [custom-instructions.md](./custom-instructions.md)
