---
source: https://antigravity.google/docs/enterprise#administrator-setup-guide
---

# Enterprise Administrator Setup, Governance and Troubleshooting

Administrator provisioning for Gemini Enterprise, human-in-the-loop tool permissions, security and governance controls, and sign-in troubleshooting.

## Signature / Usage

When contacting Google Cloud Support, include the diagnostic log file from your most recent session.

Antigravity CLI (Linux and macOS):

```bash
~/.gemini/antigravity-cli/cli.log
```

Antigravity App (macOS):

```bash
~/Library/Logs/Antigravity/language_server.log
```

### Gemini Enterprise subscription setup

To set up Gemini Enterprise subscriptions, assign user licenses, and configure IAM permissions (`roles/discoveryengine.agentspaceAdmin` for administrators and `roles/discoveryengine.agentspaceUser` for anyone using Antigravity, including administrators), follow the official Google Cloud administrator setup guide. For an overview of supported developer capabilities, see the AI developer tools overview.

In Gemini Enterprise, **AI developer tools may be disabled by default** (such as on existing subscriptions or additional regions) and must be enabled for the specific region (`global`, `us`, or `eu`) where your subscription is provisioned. An administrator must go to **Gemini Enterprise > Settings > AI developer tools** in the Google Cloud Console, select the target region, and turn on the **AI developer tools** toggle (which also enables the required `discoveryengine.googleapis.com` and `businessaicode.googleapis.com` APIs).

### Google Cloud project and API setup

New customers connecting via API need an API key to authenticate (see the API Key Quickstart Guide).

1. **Select or create a Google Cloud project**: Select an existing project or create a dedicated project for your team's Antigravity workloads. To switch to a different Google Cloud project or location, log out of the Antigravity CLI or the Antigravity App, then log back in to select your new project or region.
2. **Verify Cloud Billing**: Ensure that Cloud Billing is active for your selected Google Cloud project.
3. **Enable the API**: Enable the Gemini Enterprise API (`aiplatform.googleapis.com`) to allow Antigravity clients to connect to your project's model endpoints.
4. **Enable third-party partner models (optional)**: To allow developers to use **Anthropic Claude Opus 5.5** or **Anthropic Claude Sonnet 5.5**, enable third-party models in **Gemini Enterprise > Settings > AI developer tools** in the Google Cloud Console.

**Enable required APIs before purchasing licenses**: New Gemini Enterprise license purchases can fail or fail to provision if the **Gemini Enterprise API** (`aiplatform.googleapis.com`) is not enabled first. Enable the API in the Google Cloud Console and wait approximately five minutes for propagation before completing license purchases.

### Autonomous tool permissions and human-in-the-loop controls

Autonomous tool execution in Antigravity supports **human-in-the-loop** confirmation when using either first-party Gemini models or administrator-enabled third-party Anthropic models (`claude-opus-5-5` and `claude-sonnet-5-5`):

- **Antigravity App**: Keep **Default** (isolated terminal sandbox) or **Request Review** enabled in **Settings > General > Permission Settings** so unsandboxed shell commands, external file modifications, and MCP tool calls require explicit developer approval. Use unrestricted auto-approval (**Turbo** / **Always proceed**) only in isolated development containers or disposable branches.
- **Antigravity CLI (`agy`)**: Keep interactive tool permissions and `--sandbox=true` enabled (`seatbelt` on macOS, `bubblewrap` on Linux), or use read-only plan mode (`--mode plan`) before approving edits. Configure policies with `/permissions` or `/config`.

### Security and governance

- **Request and response logging**: Audit model interactions and maintain enterprise compliance records for your Gemini Enterprise instance.
- **VPC Service Controls (VPC-SC)**: Enforce private networking security perimeters by adding the Business AI Code API (`businessaicode.googleapis.com`) and Gemini Enterprise API (`aiplatform.googleapis.com`) to your VPC-SC perimeter.

### Troubleshooting: common sign-in and license issues

- **No licenses appear during setup**: Licenses are assigned by your organization's Google Cloud administrator. If no licenses appear when you sign in, contact your administrator to ensure your account has been granted access to a Gemini Enterprise Standard or Plus license and that AI developer tools are enabled for your region (`global`, `us`, or `eu`).
- **Missing BYOID sign-in option**: Ensure you are running the latest release of the Antigravity App, the Antigravity CLI, or your IDE extension, as enterprise authentication and BYOID support are included natively in all recent releases.
- **TLS certificate or connection errors in `us` or `eu` regions**: Global Private Google Access VIPs serve a single-level `*.googleapis.com` wildcard certificate that does not match `*.<location>.rep.googleapis.com` subdomains. If connecting to `us` or `eu` fails with an `x509` certificate mismatch or connection error, ensure `businessaicode.googleapis.com` and the regional `*.rep.googleapis.com` domains are allowlisted, and that the regional domains are routed through a Private Service Connect regional endpoint (with `businessaicode.googleapis.com` routed through your global endpoint).

## Notes

- Antigravity permissions, sandbox and policies are its own mechanisms, not Claude Code permissions (anthropic-claude-code-admin), OpenAI Codex approvals / sandbox (openai-codex) or OpenCode permissions (opencode-usage).
- Source: https://antigravity.google/docs/enterprise (retrieved 2026-12-07)

## Related

- [Enterprise sign-in](./enterprise-sign-in.md)
- [Enterprise network and regions](./enterprise-network.md)
- [Enterprise supported models](./enterprise-models.md)
