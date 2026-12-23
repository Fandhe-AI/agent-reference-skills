---
source: https://antigravity.google/docs/enterprise
---

# Enterprise Administrator Setup, Governance and Troubleshooting

Gemini Enterprise plans and administrator provisioning, centralized security controls, and sign-in troubleshooting.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/business/authentication (generating ADC for a developer machine):

```bash
gcloud auth application-default login --project YOUR_PROJECT_ID
```

### Gemini Enterprise plans

Deploy Google Antigravity with **Gemini Enterprise** for unlimited seats, pooled model quotas (shared across Gemini and Antigravity) or usage-based pay-as-you-go billing, and centralized administrator controls under the Google Cloud Terms of Service (https://cloud.google.com/terms).

Manage Gemini Enterprise in the **Gemini Admin Console (https://gemini.admin.google.com)** (no Google Cloud project required) or in the **Google Cloud console (https://console.cloud.google.com)** when you need BYOID, regional data residency, VPC Service Controls, CMEK, Cloud Audit Logs, or regulated compliance.

Looking for smaller team plans or $0-seat-fee usage billing?

You don’t need Gemini Enterprise to use Antigravity at work. Teams up to 200 seats can subscribe to **Gemini Team plans**, Workspace organizations can enable **Workspace pay-as-you-go**, and developers can bill per token via the **Gemini API**.

#### Choose your deployment model

Compare the **Gemini Admin Console** (Google-hosted, no customer-managed GCP project) and **Google Cloud console** (full GCP governance) before setting up:

| Capability | Gemini Admin Console | Google Cloud console |
| --- | --- | --- |
| **Admin console and GCP setup** | Managed in `gemini.admin.google.com`—**no customer-managed GCP project required** | Managed in the Google Cloud console (requires a GCP project, API enablement, and IAM roles) |
| **Terms of Service** | Google Cloud Terms of Service (https://cloud.google.com/terms) | Google Cloud Terms of Service (https://cloud.google.com/terms) |
| **Pooled quotas and billing** | Pooled 7-day quota across seats (Standard/Plus) or Pay-as-you-go; invoiced or upgraded self-serve Cloud Billing | Pooled 7-day quota across seats (Standard/Plus) or Pay-as-you-go; invoiced or upgraded self-serve Cloud Billing |
| **Identity** | Google SSO (Google Workspace or Cloud Identity) _(BYOID/WIF not supported today)_ | Google Cloud SSO **and** Workforce Identity Federation (BYOID) |
| **Regional data residency (DRZ)** | **Not supported today** _(global endpoint only)_ | **Supported** (`global`, `us`, `eu` multi-regions; see Gemini Enterprise locations (https://docs.cloud.google.com/gemini/enterprise/docs/locations)) |
| **VPC Service Controls (VPC-SC)** | **Not supported today** | **Supported** |
| **Audit logging and CMEK** | **Not self-serve today** _(prompt/response compliance logging enabled on request; no CMEK)_ | **Supported** (Cloud Audit Logs; CMEK applies to Cloud Logging buckets in your project, not inference) |
| **Regulated compliance** | **Not supported today** _(no HIPAA BAA)_ | **HIPAA** covered where eligible (see Google Cloud compliance (https://cloud.google.com/security/compliance) for current certifications) |

#### Supported editions

Antigravity is included with these Gemini Enterprise editions—no separate Antigravity add-on license is required:

| Edition | Licensing & quota | Billing account requirement |
| --- | --- | --- |
| **Gemini Enterprise Standard** or **Plus** _(per-seat subscriptions)_ | Per-seat monthly subscription with a **7-day rolling quota pool** across seats (for first-party Gemini models only) plus optional pay-as-you-go overages | Gemini Admin Console billing, an invoiced Cloud Billing account (or subaccount), or an upgraded self-serve Cloud Billing account with prepaid credits (https://docs.cloud.google.com/gemini/enterprise/docs/manage-prepaid-credits) |
| **Gemini Enterprise Pay-as-you-go** | **$0 seat fee** and no included quota; all usage is billed by token consumption with centralized Gemini Enterprise admin controls | Invoiced Cloud Billing account, or an upgraded self-serve Cloud Billing account with prepaid credits (https://docs.cloud.google.com/gemini/enterprise/docs/manage-prepaid-credits) |

Note

Upgrade Google Cloud Free Trial billing accounts to a paid Cloud Billing account before activating AI developer tools (free-trial Gemini Enterprise subscriptions include a limited AI developer tools quota only when linked to an invoiced billing account).

#### Administrator setup workflow

Select where your organization administers Gemini Enterprise:

#### Gemini Admin Console

If your organization manages Gemini Enterprise licenses in **`gemini.admin.google.com` (https://gemini.admin.google.com)** with no customer-managed Google Cloud project:

- **Included by default**: Antigravity access is included automatically with each assigned Gemini Enterprise Standard or Plus license—no separate Antigravity license required, and Antigravity is turned on by default.
- **Shared weekly usage pool**: Antigravity shares a weekly usage pool with Gemini, and any single-user limit configured in the Gemini Admin Console applies across both. Pay-as-you-go licenses bill every request by consumption.
- **Admin controls**: Configure permission presets (**Request Review**, **Auto** \[default\], or **Turbo**), browser use, MCP servers, and model availability under **Developer tools > Antigravity** (see Gemini Admin Console). Policy changes apply organization-wide and take up to **5 minutes** to reach local clients, or apply immediately on restart. Built-in voice dictation is also included in the Antigravity App and CLI. Compliance logging is enabled per customer on request via Google Cloud Support or your account team.
- **Models**: Allow all first-party Gemini models or select specific thinking levels across `Gemini Carbon`, `Gemini Neon`, `Gemini Helium`, and `Gemini Hydrogen` on the `global` endpoint. _(**Gemini Argon** is available in the Google Cloud console and Gemini Platform API only.)_
- **When to use Google Cloud console**: **Gemini Argon**, third-party partner models (Anthropic Claude), regional endpoints (`us` or `eu`; see Gemini Enterprise locations (https://docs.cloud.google.com/gemini/enterprise/docs/locations)), Workforce Identity Federation (BYOID), VPC Service Controls, self-serve Cloud Audit Logs (with CMEK on Cloud Logging buckets), and Google Cloud compliance offerings (https://cloud.google.com/security/compliance) such as HIPAA require the **Google Cloud console** path.

#### Google Cloud console

Complete these steps in the Google Cloud console (https://console.cloud.google.com) before developers sign in:

1. **Prepare your Google Cloud project and billing**:

   - Select or create a Google Cloud project (https://console.cloud.google.com/projectselector2) and link an eligible Cloud Billing account (https://console.cloud.google.com/billing).
   - If you’re purchasing a new subscription, enable **Discovery Engine API (`discoveryengine.googleapis.com`) (https://console.cloud.google.com/apis/library/discoveryengine.googleapis.com)** and **Business AI Code API (`businessaicode.googleapis.com`) (https://console.cloud.google.com/apis/library/businessaicode.googleapis.com)** and wait ~5 minutes before purchasing. For pay-as-you-go overages or third-party models, also enable **Agent Platform API (`aiplatform.googleapis.com`) (https://console.cloud.google.com/apis/library/aiplatform.googleapis.com)** (the Gemini Platform API).
2. **Grant required IAM roles**:

   - **Administrators**: Grant **Gemini Enterprise Admin** (`roles/discoveryengine.agentspaceAdmin`) to configure settings and view metrics.
   - **All Antigravity users (including admins)**: Explicitly grant **Gemini Enterprise User** (`roles/discoveryengine.agentspaceUser`). The Admin role alone doesn’t grant end-user access.
3. **Turn on AI developer tools for your region**:

   - Open **Gemini Enterprise > Settings > AI developer tools** and select your subscription’s multi-region (`global`, `us`, or `eu`).
   - Turn on **AI developer tools** (this provisions the Google-managed service agent and enables `discoveryengine.googleapis.com` and `businessaicode.googleapis.com` if they aren’t already enabled).
   - _New subscriptions enable this by default in their purchase region; existing subscriptions or additional regions must be toggled on manually._
4. **Configure security, feature, and model policies**:

   - Review **Outside of file access policy** _(defaults to `Deny`—switch to `Always ask` for approval prompts)_, **Sandbox mode**, **Browser access**, **MCP servers**, and **`/boost` / `/teamwork` / `/swarm`** toggles (see Admin controls and security).
   - _(Optional)_ Set single-user weekly quota limits (https://docs.cloud.google.com/gemini/enterprise/docs/quotas-and-pay-as-you-go-usage#single-user-quota-limits) or turn on **Pay-as-you-go usage above quota**—required on Standard and Plus before enabling **Anthropic Claude Opus 5.5** and **Claude Sonnet 5.5** under Model availability (https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings#enable-third-party-models).
5. **Assign licenses and onboard developers**:

   - Assign Standard or Plus seats on **Manage users** in Gemini Enterprise.
   - Share Enterprise authentication so developers can sign in via Google Cloud SSO, BYOID/WIF, or ADC.

### Security and governance

In Google Cloud–managed Gemini Enterprise, administrators centrally govern agent permissions, external network/MCP access, multi-agent capabilities, and compliance logging under **Gemini Enterprise > Settings > AI developer tools** (Google Cloud settings reference (https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings)).

Managing Antigravity in the Gemini Admin Console?

- **Gemini Team plans, Workspace, and Google-hosted Gemini Enterprise**: Configure permission presets, browser/MCP allowlists, remote features, and allowed models in the **Gemini Admin Console guide**.
- **Google Cloud–only governance**: **VPC Service Controls**, self-serve **Cloud Audit Logs** (with CMEK on Cloud Logging buckets), and Google Cloud compliance offerings (https://cloud.google.com/security/compliance) such as **HIPAA** require Google Cloud–managed Gemini Enterprise. _(Compliance logging for Gemini Enterprise in the Gemini Admin Console is enabled on request.)_
- **Block personal accounts on your network** _(Gemini Enterprise and Google Cloud project deployments only)_: See Prevent sign-in with personal Google Accounts.

#### Centralized Gemini Enterprise policies

Each administrator control in **Settings > AI developer tools**, its initial default, and the corresponding feature guide:

| Policy area | Google Cloud console setting | Default | Behavior and linked feature guide |
| --- | --- | --- | --- |
| **Workspace file boundary** | **Outside of file access policy** | `Deny` | Controls access to files outside the active workspace (`Deny`, `Always ask`, or `Allow`). _Switch to `Always ask` for approval prompts on external paths._ See Permissions. |
| **Terminal & sandboxing** | **Terminal auto-execution mode** & **Sandbox mode** | `Require review` / `Disabled` | Require approval (`Require review`), isolate commands in the OS container (`Proceed in sandbox`), or enforce **Sandbox mode**. See Terminal sandbox. |
| **Browser agent** | **Browser access**, **Allowed URLs**, and **Browser JavaScript auto-execution mode** | `Disabled` | Enables `/browser`, restricts navigation to an explicit URL allowlist, and governs JavaScript execution (`Disabled`, `Request review`, `Allowed`). |
| **MCP servers** | **MCP servers** and **Allowed server configuration** | `Disabled` | Enables Model Context Protocol (MCP) and optionally enforces a JSON allowlist of `local_servers` and `remote_servers`. _(Required for ACP-based IDE extensions such as JetBrains IDEs and Android Studio)._ |
| **Plugins** | **Enable agent plugins** and **Enable the plugin marketplace** | `Enabled` | Governs agent plugins and the plugin marketplace (App `v2.36.0+`, CLI `v1.5.16+`, plus MDM `admin_settings.json`). See Configure plugin settings (https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings#configure-plugin-settings). |
| **Multi-agent commands** | **`/boost` command** and **`/teamwork` command** | `Enabled` | Governs `/boost` (App `v2.18.0+`, CLI `v1.2.10+`) and `/teamwork` + `/swarm` (`/swarm` requires App `v2.32.0+`, CLI `v1.5.7+`) to manage token usage. |
| **Audit and usage logging** | **Prompts and responses logging** and **Metadata logging** | `Disabled` | Records developer prompts/responses and third-party model token metadata in your Google Cloud project. Google never uses these logs for model training or human review. |

#### Cloud Audit Logs and VPC Service Controls

Request and response audit logging

Store prompt, response, and token consumption logs directly inside your organization’s Google Cloud project for security and compliance reviews. Configure logging (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging)

VPC Service Controls (VPC-SC)

Protect against data exfiltration by adding the Business AI Code API (`businessaicode.googleapis.com`), Discovery Engine API (`discoveryengine.googleapis.com`), and Gemini Platform API (`aiplatform.googleapis.com`) to your VPC-SC perimeter. Configure VPC-SC (https://docs.cloud.google.com/gemini/enterprise/docs/use-vpc-service-controls)

#### Developer-side permissions and human-in-the-loop controls

Within the boundaries set by your administrator, developers can layer local `Deny > Ask > Allow` rules across first-party Gemini and (where enabled) Anthropic Claude models.

##### How admin ceilings map to client settings

| Management surface | How developer permissions work |
| --- | --- |
| **Google Cloud console** (`Settings > AI developer tools`) | Developers see individual file access, terminal auto-execution, and sandbox controls clamped to the administrator’s limits (rather than a bundled **Permission preset** or **Auto** mode). |
| **Gemini Admin Console** _(Gemini Team plans, Workspace, Google-hosted Enterprise)_ | The admin’s **Permission preset** (**Request Review**, **Auto** \[default\], or **Turbo**) acts as a ceiling in the Antigravity App (`v2.37.0+`); developers can pick that preset or a stricter one, and wildcard allow rules are stripped below **Turbo**. In Antigravity CLI (`agy`), `auto` mode isn’t available on org-managed accounts yet, so **Request Review** and **Auto** enforce sandboxed execution with prompts outside the sandbox and workspace. |
| **Unmanaged Google Cloud pay-as-you-go** | Developers can select any preset, including **Auto**, in the App (`v2.30.0+`) and CLI (`v1.5.6+`) when the Terminal sandbox is available. |

##### Local client configuration

- **Antigravity App and IDE extensions**: Configure fine-grained `read_file`, `write_file`, `command`, `unsandboxed`, `read_url`, `execute_url`, and `mcp` rules under **Settings > Permissions** (or your extension’s permission settings).
- **Antigravity CLI (`agy`)**: Run with `--sandbox` (`seatbelt` on macOS, `bubblewrap` on Linux, `AppContainer` on Windows), inspect plans first with `/plan` (`--mode plan`), and manage rules via `/permissions` or `~/.gemini/antigravity-cli/settings.json`.

Agent permissionsFull syntax and precedence rules for allow, ask, and deny access lists in the App and CLI.

Terminal sandboxHow OS-level sandboxing isolates shell commands, filesystem paths, and outbound network traffic.

Workspace trustHow Restricted Mode blocks untrusted repository customizations in the Antigravity App while keeping organization-managed customizations active.

### Troubleshooting

Use this guide to resolve common sign-in, plan selection, billing, IAM, policy, and regional networking issues across **Gemini Team plans**, **Google Workspace**, **Gemini Enterprise**, and **Google Cloud** deployments.

#### Common sign-in and license issues

##### Sign-in and plan selection

****No plan found** (or _No plan found for this account_):**

- **Cause**: Workspace pay-as-you-go isn’t set up yet, prepaid credits are at `$0`, **Google Cloud Platform** is turned off in the Google Admin console, or your Workspace subscription isn’t eligible.
- **Resolution**: Click **Get access through my organization** (or **Request access**), or ask a Workspace super administrator to turn on **Pay-as-you-go usage** and add prepaid credits in the Gemini Admin Console (see Set up pay-as-you-go). To connect a Google Cloud project instead, click **Use a Google Cloud project ID** (see Gemini API).

****Multiple plans or licenses appear during sign-in**:**

- **Cause**: Your account has access through more than one path (for example, Workspace pay-as-you-go and a Google Cloud project license).
- **Resolution**: On **Select plan**, choose the plan your team uses under **Your plans**. Google Workspace and Gemini Admin Console plans appear as **`<Tier name> for <Organization>`** (such as **Google Workspace Business Standard for acme.com** or **Google AI Expanded Access for acme.com**), while Google Cloud console licenses appear as **Gemini Enterprise <Edition> - <project-id>**.

****Signed in with a personal account or personal plan instead of a business plan**:**

- **Cause**: Signed in with a `@gmail.com` account, or selected a personal plan on **Select plan**.
- **Resolution**: If you’re signed in with your work account, open **Settings > Account** and click **Manage** next to **Your plan**. If you signed in with `@gmail.com`, sign out (run `/logout` in the CLI) and click **Continue with Google** with your work account.

****BYOID sign-in fails in Android Studio**:**

- **Cause**: Android Studio doesn’t support third-party Workforce Identity Federation providers.
- **Resolution**: Use VS Code, JetBrains IDEs, the Antigravity App, or the Antigravity CLI (`agy`).

##### Billing, quotas, and prepaid credits

****Antigravity shows “Starter Quota” on a Team Standard free trial**:**

- **Symptom**: Users on a **Team Standard** free trial can sign in to Antigravity, but the app displays **Starter Quota** instead of full Team Standard quota, and Remote Agents and Remote Control aren’t available.
- **Cause**: This is expected for standalone **Team Standard** free trials (organizations without another active paid Google Workspace subscription); Starter Quota access is also subject to account eligibility. Organizations with an existing active paid Google Workspace subscription receive full quota and remain eligible for remote features during a Team Standard trial. Verifying your domain doesn’t change trial quota.
- **Resolution**: Full quota and remote-feature eligibility unlock automatically when your trial converts to a paid subscription (remote features are off by default; see Remote features). To unlock full quota right away, ask your administrator to end the free trial early and start paid service in the Google Admin console (https://admin.google.com) under **Billing > Subscriptions** (click **Start paid service**, then **Start paid service now**). Ending a free trial early prorates charges for the current month and can’t be undone. Quota typically updates within **15 minutes**. See Gemini Team plans for details.

****Pay-as-you-go isn’t available** (subscription, free trial, or region error):**

- **Error messages**: `"Antigravity is not currently available in your subscription."`, `"Pay-as-you-go isn't available for this account yet"`, `"Pay-as-you-go usage isn't available during your free trial."`, or `"Pay-as-you-go isn't available in your region"`.
- **Cause**: Your Google Workspace subscription is billed by **invoice (offline terms)**, managed through a **reseller (resold)**, uses a **non-card payment method** (such as PayPal or SEPA), is in a **free trial**, is in an **unsupported country/region**, or is on an ineligible edition (Education, Nonprofit, Frontline, or Essentials).
- **Resolution**: Gemini Admin Console pay-as-you-go requires a paid, direct online, card-paying Business or Enterprise subscription (or the **Google AI Expanded Access** add-on) in a supported region. End your free trial in admin.google.com (https://admin.google.com) to switch to a paid subscription, or deploy Gemini Enterprise plans (via the Google Cloud console, Google Cloud Sales, or an authorized reseller) or connect a Google Cloud project or API key.

****Payment information or payment method needs updating**:**

- **Error messages**: `Your payment information needs to be updated.` (**Fix now**) or `Your payment method needs updating` (**Update payment method**).
- **Cause**: Your Workspace payment method requires verification or mandate approval before pay-as-you-go billing can activate.
- **Resolution**: Click **Fix now** (or **Update payment method**) in the Gemini Admin Console (https://gemini.admin.google.com) to update your card or approve the payment mandate. Pay-as-you-go stays off until the payment alert is resolved.

****Organization’s prepaid credit balance is exhausted**:**

- **Error message**: `"Your organization's prepaid balance is insufficient. Contact your administrator to add prepaid credits."`
- **Cause**: Shared prepaid credits are `$0` or slightly negative (from asynchronous usage deduction), auto-reload is off or reached its monthly cap, or the billing account is on hold/closed.
- **Resolution**: Ask your Workspace super administrator to click **Buy credits** (clearing any negative balance) or raise the auto-reload limit under **Usage & spend** in the Gemini Admin Console (https://gemini.admin.google.com), and allow up to **5 minutes** for access to resume (or ask your Cloud Billing administrator for self-serve Gemini Enterprise credits). If the switch is disabled with `...Please make sure your payments info is updated in admin console.` or `...Please contact support.`, update payment details in admin.google.com (https://admin.google.com) or contact **Google Workspace Support**.

****5-hour or weekly per-user quota is exhausted** (Gemini Team plans):**

- **Cause**: You reached your individual 5-hour or weekly Gemini quota limit on a **Gemini Team Standard** or **Team Premium** plan and pay-as-you-go overages are off.
- **Resolution**: Check your remaining quota and local reset time in **Settings** > **Models** (or **View Usage** in the model selector) in the Antigravity App, or by running `/usage` in the Antigravity CLI, and wait for the window to reset—or ask your administrator to enable pay-as-you-go prepaid credits under **Usage & spend** in the Gemini Admin Console (https://gemini.admin.google.com).

****Weekly pooled quota is exhausted** (with a reset time shown):**

- **Cause**: Your Gemini Enterprise edition’s 7-day shared quota pool (or single-user weekly limit) is used up and pay-as-you-go overages are off.
- **Resolution**: Wait until the displayed quota reset time, or ask your administrator to enable pay-as-you-go usage above quota.

##### Gemini Enterprise and Google Cloud IAM

****No Gemini Enterprise license was found for this project and location**:**

- **Error messages**: `No Gemini Enterprise license was found for this project and location` or `No license available for this project and location`.
- **Cause**: Missing seat, disabled regional toggle, or ineligible billing account.
- **Resolution**: Verify in the Google Cloud console that (1) your project links to an invoiced or upgraded self-serve Cloud Billing account _(upgrade out of Google Cloud Free Trial)_, (2) **AI developer tools** is toggled **On** for your location (`global`, `us`, or `eu`), and (3) your user has both an assigned seat (Standard/Plus) and `roles/discoveryengine.agentspaceUser`.

****Administrator can configure settings in the Google Cloud console, but can’t sign in**:**

- **Cause**: Missing end-user IAM role.
- **Resolution**: `roles/discoveryengine.agentspaceAdmin` does not grant end-user access. Grant the administrator `roles/discoveryengine.agentspaceUser` as well.

****Service agent `SERVICE_AGENT_EMAIL` not found**:**

- **Cause**: Missing Business AI Code service identity on the project.
- **Resolution**: In **Gemini Enterprise > Settings > AI developer tools**, turn the **AI developer tools** toggle **Off** and back **On** _(your settings are preserved)_, or provision the identity via `gcloud beta services identity create --service=businessaicode.googleapis.com --project=PROJECT_ID` and bind `roles/businessaicode.serviceAgent` (Service agent troubleshooting (https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings#service-agent-not-found)).

##### Policies, tools, and networking

****Agent can’t read files outside the workspace folder**:**

- **Cause**: Initial security policy default.
- **Resolution**:
  - **Google Cloud console (Gemini Enterprise)**: Under **Gemini Enterprise > Settings > AI developer tools**, **Outside of file access policy** defaults to `Deny` on first setup—switch it to `Always ask` to let developers approve external file access.
  - **Gemini Admin Console (Gemini Team plans and Workspace)**: Under **Developer tools > Antigravity > Security**, **Permission preset** defaults to **Auto** (outside-workspace file access requires approval); developers can approve prompts or admins can adjust the preset (see Gemini admin console).

****MCP tools or `/browser` aren’t available**:**

- **Cause**: Disabled by default in the Google Cloud console, or turned off by an administrator.
- **Resolution**:
  - **Google Cloud console (Gemini Enterprise)**: Enable **MCP servers** or **Browser access** under **Gemini Enterprise > Settings > AI developer tools** (disabled by default; see Admin controls and security).
  - **Gemini Admin Console (Gemini Team plans and Workspace)**: Check **Developer tools > Antigravity > Security** to confirm **MCP servers** and **Browser** are turned on (enabled by default).

****`x509` TLS certificate mismatch in `us` or `eu` regions**:**

- **Cause**: Global Private Google Access / PSC wildcard certificate (`*.googleapis.com`) doesn’t match multi-level `*.<location>.rep.googleapis.com` hostnames.
- **Resolution**: Route `businessaicode.<location>.rep.googleapis.com` and `aiplatform.<location>.rep.googleapis.com` through a **regional** Private Service Connect endpoint while keeping `businessaicode.googleapis.com` and `cloudcode-pa.googleapis.com` on your global endpoint. See Networking and endpoints.

#### API provisioning order before purchasing licenses

Caution

**Enable `discoveryengine.googleapis.com` and `businessaicode.googleapis.com` before purchasing new subscriptions**: New Gemini Enterprise subscription purchases in the Google Cloud console can fail to provision if the **Discovery Engine API** (`discoveryengine.googleapis.com`) and **Business AI Code API** (`businessaicode.googleapis.com`) aren’t enabled first _(also enable the **Gemini Platform API**, `aiplatform.googleapis.com`, if using pay-as-you-go overages or third-party models)_. Enable the APIs in the Google Cloud console and wait about 5 minutes for propagation before completing your purchase.

#### Collect diagnostic logs for support

- **Google Workspace administrators**: Open a Tech or Billing case with Google Workspace Support from the Gemini Admin Console (https://gemini.admin.google.com) or Google Admin console (https://admin.google.com) _(you don’t need a Google Cloud Support account)_.
- **Gemini Enterprise and Google Cloud administrators**: Open a case with Google Cloud Support.
- **Developers and end users**: Contact your organization’s IT administrator with the diagnostics below (or submit in-app feedback via **Settings > Give Feedback** with **Attach Antigravity server logs** selected).

Include any error message (and trace ID, if shown) along with the log file from your most recent session:

- **Antigravity CLI**:
  - **Linux and macOS**: `~/.gemini/antigravity-cli/cli.log` _(earlier session logs are in `~/.gemini/antigravity-cli/log/`)_
  - **Windows**: `%USERPROFILE%\.gemini\antigravity-cli\cli.log` _(earlier session logs are in `%USERPROFILE%\.gemini\antigravity-cli\log\`)_
- **Antigravity App**:
  - **macOS**: `~/Library/Logs/Antigravity/language_server.log` _(and `main.log`)_
  - **Linux**: `~/.config/Antigravity/logs/language_server.log` _(and `main.log`)_
  - **Windows**: `%APPDATA%\Antigravity\logs\language_server.log` _(and `main.log`)_

## Notes

- Antigravity permissions, sandbox and policies are its own mechanisms, not Claude Code permissions (anthropic-claude-code-admin), OpenAI Codex approvals / sandbox (openai-codex) or OpenCode permissions (opencode-usage).
- Source: https://antigravity.google/docs/enterprise, https://antigravity.google/docs/business/security, https://antigravity.google/docs/business/troubleshooting (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [Enterprise sign-in](./enterprise-sign-in.md)
- [Enterprise network and regions](./enterprise-network.md)
- [Enterprise supported models](./enterprise-models.md)
