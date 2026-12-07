---
source: https://docs.grok.com/build/agents-window/enterprise/admin-setup-guide
---

# Admin setup guide

A brief digest of key actions to set up an organization in Grok Build, from the Grok Build Admin Dashboard at https://grok.com/dashboard.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/enterprise/identity-and-access-management (the `AllowedTeamIDs` step below links there):

```text
cursorAuth.allowedTeamId
AllowedTeamId
```

### Understand security processes and certifications

- Review the Trust Center (https://trust.cursor.com/) for information on audits, certifications, policies and subprocessors
- Read Grok Build's security brief (https://cursor.com/security)

### Set up identity and access

1. Complete SSO with Okta, Entra, or any SAML 2.0 provider
2. Optionally enable SCIM for automated provisioning
3. Optionally configure Organizations, Teams and Groups if further organization beyond a single Team is necessary. Consult your account team for guidance on the ideal org setup.

### Connect your Git platform

Before anyone can start a Cloud Agent from a repository, a Grok Build account admin needs to connect source control for the account. Supported: GitHub (Cloud and Enterprise Server), GitLab (Cloud and Self-Hosted), Bitbucket Cloud, Azure DevOps (integration pages: https://docs.grok.com/build/agents-window/integrations/github, `/gitlab`, `/bitbucket`, `/azure-devops`).

### Deploy and monitor

1. Deploy Grok Build and configure MDM policies for managed devices and extensions
2. Configure AllowedTeamIDs via MDM, to restrict personal Grok Build account use on company devices
3. Use the Dashboard to monitor usage and set alerts
4. For a deeper security pass, follow Security and Privacy Hardening

### Enable suggested features for your team

- Enable browser automation for built-in agent browser testing
- For JetBrains IDEs (IntelliJ, and others), install the Grok Build Agent via ACP. This is included with Grok Build and does not require a separate JetBrains AI license

## Notes

- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/admin-setup-guide (retrieved 2026-12-07)

## Related

- Enterprise overview (https://docs.grok.com/build/agents-window/enterprise; added to this skill in a later split PR)
- Identity and access management (https://docs.grok.com/build/agents-window/enterprise/identity-and-access-management; added to this skill in a later split PR)
- Security and privacy hardening (https://docs.grok.com/build/agents-window/enterprise/security-hardening; added to this skill in a later split PR)
- Organizations (https://docs.grok.com/build/agents-window/enterprise/organizations; added to this skill in a later split PR)
