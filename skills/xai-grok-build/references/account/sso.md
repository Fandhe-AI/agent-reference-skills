---
source: https://docs.grok.com/build/agents-window/account/teams/sso
---

# SSO

SAML 2.0 SSO is available at no additional cost on Teams and Enterprise plans. Use your identity provider (IdP) to authenticate team members without separate Grok Build accounts. This page covers team-level SSO in Team Settings; Enterprise org admins configure SSO in the Organization's Settings.

## Signature / Usage

Error code Microsoft Entra ID returns when the user is not assigned to the Grok Build enterprise app:

```text
AADSTS50105
```

Configure (team admin): open https://grok.com/dashboard/workspace-settings?section=single-sign-on, expand Single Sign-On (SSO), click Configure next to SSO-Provider Connection Settings and follow the wizard (in your IdP, for example Okta: create a SAML application, configure SAML settings with Grok Build's information, set up Just-in-Time (JIT) provisioning), then click Configure next to Domain Verification Settings to verify your users' domain.

## Options / Props

| Item | Detail |
| --- | --- |
| Prerequisites | A Teams plan (or a team still using team-level SSO), admin access to your IdP (for example Okta), admin access to your Grok Build team |
| View configuration | Same settings page; Configure next to SSO-Provider Connection Settings (connection details) and Domain Verification Settings (verified domains) |
| Multiple domains | Verify each domain separately in Grok Build and configure each in your IdP |
| Provider guides | https://workos.com/docs/integrations (Okta, Azure AD, Google Workspace, and more) |

## Notes

- Once domain verification and the SSO provider connection are active, users on that domain must sign in with SSO; there is no separate enforcement toggle. New users auto-enroll when signing in through SSO; manage users through your IdP.
- User is not assigned to this application (Microsoft Entra ID `AADSTS50105` or equivalent): the IdP blocks sign-in because the user isn't assigned to the Grok Build enterprise app. Assign the user directly or as a direct member of an assigned group (nested groups often fail), wait a few minutes, then sign in again.
- Other issues: verify the domain, ensure SAML attributes are mapped, confirm the connection is active, and match first and last names between the IdP and Grok Build.
- Enterprise org-level SSO is configured in the Organization's Settings (see Organizations and Identity and access management). Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/sso (retrieved 2026-12-07)

## Related

- [SCIM provisioning](./scim.md)
- [Organizations](../enterprise/organizations.md)
- [Identity and access management](../enterprise/identity-and-access-management.md)
- [Session management](../security/sessions.md)
