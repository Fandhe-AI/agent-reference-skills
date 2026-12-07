---
source: https://docs.grok.com/build/agents-window/enterprise/identity-and-access-management
---

# Identity and access management

Controls who can use Grok Build in your organization and what they can do: authentication, user provisioning, and device-management policies.

## Signature / Usage

Allowlist model for `extensions.allowed`; block specific extensions while keeping everything else allowed:

```json
{
  "*": true,
  "untrusted-publisher": false
}
```

Restrict installs to an approved set (full extension IDs, version pins, or a release channel):

```json
{
  "anysphere": true,
  "github": true,
  "esbenp.prettier-vscode": true,
  "ms-azuretools.vscode-containers": false,
  "dbaeumer.vscode-eslint": ["3.0.0"],
  "github.vscode-pull-request-github": "stable"
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `cursorAuth.allowedTeamId` (setting) | comma-separated string, e.g. `"1,3,7"` | Team IDs permitted to log into Grok Build. A user logging in with another team ID is forcefully logged out, an error is shown, and further authentication attempts are blocked until a valid team ID is used. |
| `AllowedTeamId` (MDM policy) | string | Comma-separated list of authorized team IDs. Overrides the `cursorAuth.allowedTeamId` setting on users' devices. |
| `extensions.allowed` (setting) | JSON object | Keys are publisher names or full extension IDs; values are booleans (allowed or not). Allowlist model: once any entry exists, everything not listed is blocked. |
| `AllowedExtensions` (MDM policy) | JSON string | Defines the allowed publishers and extensions. Overrides both the admin portal setting and user-configured `extensions.allowed`. |
| `security.workspace.trust.enabled` (setting) | boolean | `true` enables workspace trust prompts; `false` disables the feature (all workspaces automatically trusted). |
| `WorkspaceTrustEnabled` (MDM policy) | boolean (`true` or `false`) | Overrides `security.workspace.trust.enabled` on users' devices. |

## Notes

- Set up identity controls in this order: SSO, SCIM, MDM policies (allowed team IDs and extensions), then assign roles.
- SSO: SAML 2.0 with providers like Okta, Azure AD, Google Workspace, and OneLogin. SSO can be required for all team members, blocking password-based authentication entirely. For multiple linked teams, use shared org-level SSO through Organizations; team-level SSO stays supported.
- SCIM 2.0 provisioning (Enterprise plans with SSO enabled) manages team members and directory groups: new employees get access when added to the right group, departing employees lose access when removed from the identity provider, group membership changes propagate automatically.
- Organization-level identity: Org SSO (one login setup for every team); Org SCIM (sync directory groups into Organization Groups); team membership from groups (map an Organization Group to a team); consolidate separate team identity providers into one organization identity provider from the dashboard.
- RBAC: Grok Build teams have three roles: Members, Admins, and Unpaid Admins.
- MDM: macOS MDM policies and Intune / Group Policy on Windows are supported.
- Allowed team IDs prevent logging into personal Grok Build accounts on corporate devices (which might lack Privacy Mode). Device management enforces this on the computer; the tenancy restriction header limits organizations and teams on traffic from your network.
- `extensions.allowed` is an allowlist: setting it to `{"anysphere": false}` blocks every other publisher too, because nothing else is on the allowlist. Use the `"*": true` wildcard (least specific match) to deny only specific entries.
- Admin portal: team admins configure allowed extensions in the team dashboard under Security & Identity; leave the field empty to stop pushing a value. Clearing it does not remove the policy clients already applied: to reset everyone to allow all, deploy `{"*": true}` first, wait for clients to pick it up, then clear the field. Requires Agents Window version 2.1 or later.
- The `.cursor` folder is created at the repository root and holds project-specific settings, project rules and context. It can be checked into source control and is visible to anyone with repository access; do not put sensitive information in rules files. Rules and commands can also be managed on the team dashboard.
- Workspace trust: when enabled, users are prompted to trust each new workspace, untrusted workspaces run in a restricted mode, and trust decisions are remembered per workspace.
- The Grok Build TUI signs in with `grok login`, enterprise OIDC, or an API key, and pins sign-in to your team with `force_login_team_uuid` (see https://docs.grok.com/build/enterprise#authentication).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/identity-and-access-management (retrieved 2026-12-07)

## Related

- [Tenancy restriction](./tenancy-restriction.md)
- [Organizations](./organizations.md)
- [Organization groups](./organization-groups.md)
- [Privacy and data governance](./privacy-and-data-governance.md)
