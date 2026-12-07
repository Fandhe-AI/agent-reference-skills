---
source: https://docs.grok.com/build/agents-window/security
---

# Security overview

Grok Build's access controls answer four questions: who a person is, what a credential can do, where a request comes from, and what happened afterward. Team and organization admins manage them from the Security and API Keys pages of the dashboard (https://grok.com/dashboard); the admin role on the team or organization is required to change them.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/security/api-keys (the page links to API keys as the credential layer; authenticate with Basic auth, key as username):

```bash
curl https://api.cursor.com/teams/members \
  -u YOUR_API_KEY:
```

## Options / Props

| Layer | What it controls | Where to read more |
| --- | --- | --- |
| Identity | Who can sign in, and how accounts are created and removed | SSO, SCIM, Identity and access management |
| Credentials | What a script, service, or integration can do without a person present | API keys and service tokens, Service accounts |
| Sessions | Where each person is signed in, and how to end that access | Session management |
| Network | Which addresses can reach Grok Build, and which destinations agents can reach | Network controls |
| OAuth applications and trusted issuers | Which third-party apps can act for users who approve them, and which of your own backends can mint tokens | OAuth applications, Trusted issuers |
| Workloads | How machines prove who they are without a stored secret | Workload identity |
| Audit | A record of security events and admin changes | Audit logs |

## Notes

- Identity: connect your identity provider with SSO and provision with SCIM so access ends when someone leaves. Roles decide who can change security settings.
- Credentials: each credential should do one job. API keys carry permissions and an expiry chosen at creation; service accounts give automation an identity not tied to an employee.
- Sessions: every sign-in creates a session on one client (browser, desktop app, TUI, mobile app). Members can review and revoke their own; admins can do the same for members.
- Network: two controls pointing in opposite directions. Inbound: the IP allowlist limits where members can sign in and call Grok Build from. Outbound: network access settings limit the destinations agents can reach.
- OAuth applications vs trusted issuers: OAuth apps send the user to a consent page and receive tokens for the access they approve (use for apps serving users outside your team or when each user must consent). Trusted issuers: your identity provider or backend signs a short JWT that Grok Build exchanges for an access token lasting at most an hour, valid only inside the team or organization that owns the issuer; an admin chooses scopes and lifetime, and members see no consent page.
- Workloads: a machine can present a signed OIDC token in place of a stored key. Cloud Agents use one to reach your cloud, and a self-hosted pool controller uses one to sign in.
- Audit: audit logs record supported sign-in, credential, and security-setting events. Changes to trusted identities don't appear in audit logs yet.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security (retrieved 2026-12-07)

## Related

- [API keys and service tokens](./api-keys.md)
- [Session management](./sessions.md)
- [Network controls](./network-controls.md)
- [OAuth applications](./oauth-applications.md)
- [Trusted issuers](./trusted-issuers.md)
- [Workload identity](./workload-identity.md)
- Security and privacy hardening (https://docs.grok.com/build/agents-window/enterprise/security-hardening; added to this skill in a later split PR)
- Privacy and data governance (https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance; added to this skill in a later split PR)
- Tenancy restriction (https://docs.grok.com/build/agents-window/enterprise/tenancy-restriction; added to this skill in a later split PR)
