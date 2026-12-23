---
source: https://docs.grok.com/build/agents-window/account/teams/agentic-settings
---

# Agentic settings

Give [Cloud Agents](../cloud-agents/overview.md) the ability to view and update your team's admin settings directly from chat.

For example, ask an agent:

## Signature / Usage

Example request from the source page:

```text
Set Michael's spend limit to $200 and turn off voice chat for the team.
```

## Options / Props

> "Set Michael's spend limit to $200 and turn off voice chat for the team."

The agent previews both changes for Michael in one approval card with before-and-after values, and only applies them when you click **Approve**.

> [!NOTE]
>
> We run automated review on every change before showing the approval card. Always double-check the diff before clicking **Approve**.

### Who can use agentic settings

Organization and team admins can view and update supported settings in Cloud Agent chats:

- **Organization admins:** any team in the organization.
- **Team admins:** any team where they are an admin.

Non-admins can't read or update admin settings. Check your role and permissions on the [Members page](https://grok.com/dashboard/members).

### Turn agentic settings on or off

Toggle Agentic Settings under **Security** in the dashboard:

- **Org admins:** Allow teams to use Agentic Settings, or lock it off for every team in the org.
- **Team admins:** Turn Agentic Settings on or off for their team when the org allows it.

### How approval works

Every change requires explicit approval on web.

1. **Request a change in chat**

   Ask a Cloud Agent to check or update team settings. The agent validates each value without saving anything and stages the change. During dry-run staging, before showing any approval card, an automated intent check verifies the staged change against your chat instructions and withholds the card if it doesn't pass. Multiple changes in one turn combine onto one card, up to 20 setting changes or 100 member spend limits per batch.

2. **Review the approval card**

   The card shows the setting name, team name, summary, before-and-after values, and expiration countdown.

3. **Approve or cancel on the web**

   On the web app, select **Approve** to apply the change or **Cancel** to discard it. In the desktop app, the card shows "This change needs your approval on the web." with an **Approve on web** button that opens the chat in your browser.

4. **Verify and apply automatically**

   Selecting **Approve** verifies your web session, confirms the setting hasn't changed since staging, applies the change, and writes an audit log entry.

### What agents can and can't change

Team settings fall into two groups: settings an agent can update with web approval, and settings that are blocked from agent changes and managed on the web.

#### Settings an agent can update

| Area | Any team plan | Enterprise only |
| :--- | :--- | :--- |
| **Team profile and sharing** | Team name, pull request review destination, voice chat, Projects, verify changes in Projects, member profile visibility policy, shared conversations, shared canvases | Grok Build product access, Grok Build group access mode, conversation insights, Grok Build Blame, commit and PR attribution, personal skills sync for Cloud Agents, Agents Window early preview for all members |
| **Spend and billing** | Member spend limits (additional usage; up to 100 per batch), admin-only usage pricing | Member spend limits (pooled monthly limits), usage limit requests |
| **Models** | Default model policy, Claude prompt caching TTL | Disable personal model API keys (BYOK), legacy model allowed and blocked lists, new chat model reset |
| **Members and invites** | Restrict invites to admins, invite link maximum lifetime, require admin approval for invite link joins | None |
| **Security and access** | Disable personal API key creation, X account linking, restrict Grok API key creation to admins | Workspace trust enforcement, extension signature verification, extension marketplace install cooldown, extension VSIX sideload policy, CLI and headless access control |
| **Plugins and integrations** | Default connector execution placement | Marketplace leaderboard, first-party plugin allowlist, integrations visibility |
| **Origin and Grok Bot** | Origin codebase, Grok Bot template export policy | Grok Bot group access mode |

Member spend limit changes are refused when individual spend limits are disabled for your team or overridden by an organization or group policy. Parent locks also apply in chat, such as SSO or SCIM locking X account linking, Legacy Privacy Mode locking Origin and Grok Bot settings, and organization spend or credit-request locks overriding team settings.

#### Settings an agent can never change

Manage these controls directly in the Grok Dashboard. Agents can't edit them, never ask for secrets, and link you to the relevant dashboard page for web-managed areas:

- **Agentic settings and privacy:** Team and organization agentic settings toggles, team Privacy Mode (including zero-data-retention and migration choices), and team data exports
- **Network and agent guardrails:** Network egress lists, inbound IP allowlists, private tunnels, MCP server and plugin allowlists, auto-run, sandbox, ignore-file controls, and team-managed hooks
- **Authentication, secrets, and API keys:** SSO, SCIM directory sync, domain verification, private inference, organization security policies, team, organization, and Grok API keys, service accounts, OIDC trusted issuers, OAuth applications, and Cloud Agent team secrets
- **Billing plans and team membership:** Billing plans, payment methods, invoices, team spend caps, on-demand pricing setup, spend alerts, inviting or removing members, changing member roles, join requests, and team groups
- **Cloud Agents, Grok Bot, and Origin security:** Cloud Agent environments, startup scripts, worker pools, and access restrictions; Grok Bot network policies, capabilities, trusted CA certificates, and setup scripts; Origin inbound IP allowlists, SSH certificate authorities, and destructive repository actions
- **Model matrices and workspace resources:** Model allowlist matrices, model rate limits, BYOK credentials, LLM Gateway endpoints, team rules, custom commands, repository blocklists, Bugbot, integrations (including Slack), published apps, team marketplaces, and Grok or Grok Bot provisioning
- **Group policy overrides and account lifecycle:** Group security policy overrides, closing a team, identity-provider merges, and enterprise organization migrations

### Audit log

On Enterprise plans, agent-applied setting changes and team or organization toggle changes appear in the [Audit Log](https://grok.com/dashboard/audit-logs) and the organization Audit Log.

Agent-applied changes appear under the approving admin with **(Cloud Agent)** on the event row: one audit row per standard team setting change, and one row per changed member for spend limit updates.

- **Team settings rows:** Opening a row shows before-and-after values along with **Source** (`Cloud Agent`), **Agent ID**, **Approval** (`Approved on web card`), and **Approved at**.
- **Member spend limit and standalone setting rows:** In addition to those fields, these rows include **Approver session** (`Web session`), **Approval card ID**, **Web session**, **Payload hash**, and **Approved diff** (including `Batch item X of Y` for batched spend limit updates).

See [Compliance and monitoring](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#audit-logs) for Audit Log API endpoints and SIEM streaming.

## Notes

- Source: https://docs.grok.com/build/agents-window/account/teams/agentic-settings (retrieved 2026-12-23)

## Related

- [account index](./README.md)
