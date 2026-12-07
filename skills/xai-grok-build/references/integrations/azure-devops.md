---
source: https://docs.grok.com/build/agents-window/integrations/azure-devops
---

# Azure DevOps

Connects Azure DevOps Services repositories to Cloud Agents and Bugbot (public beta, `dev.azure.com` only; Azure DevOps Server is not supported).

## Signature / Usage

Consent link for the one-time Microsoft Entra admin consent (replace `{your-tenant-id}`):

```text
https://login.microsoftonline.com/{your-tenant-id}/v2.0/adminconsent?client_id=29df4809-337a-4255-bd57-d4a1476b0e65&redirect_uri=https://cursor.com/azure-devops-connected&scope=499b84ac-1321-427f-aa17-267ca6975798/.default%20offline_access%20openid%20profile
```

Supported repository URL format:

```text
https://dev.azure.com/{organization}/{project}/_git/{repository}
```

Setup (connect): Integrations in the dashboard (https://grok.com/dashboard/integrations), click Connect next to Azure DevOps, sign in with the Microsoft account used for Azure DevOps, approve the Microsoft Entra OAuth consent, select repositories, configure Cloud Agents. Disconnect from the same dashboard row.

## Options / Props

Connection permissions:

| Access | Purpose |
| ------ | ------- |
| **Organizations and projects** | List the Azure DevOps organizations, projects, and repositories you can access |
| **Code repositories** | Clone repositories and create working branches |
| **Pull requests** | Open, update, and merge pull requests created by Cloud Agents |

Identities used:

| Action | Azure DevOps identity |
| ------ | --------------------- |
| Bugbot review comments, inline comments, and build statuses | Cursor service principal |
| Bugbot service hook installation and removal | Cursor service principal |
| Git clone, branch push, commits, and pull request creation by Cloud Agents | The connected Azure DevOps user |

## Notes

- Not yet supported: Automations, Bugbot autofix, Security Review, and Vulnerability Remediation (these work with GitHub).
- Bugbot setup (once per organization): a Project Collection Administrator connects Azure DevOps and turns Bugbot on for a repository; a Microsoft Entra ID administrator (Global Administrator, Application Administrator, or Cloud Application Administrator) grants tenant admin consent; a project administrator adds the service principal to the Project Administrators group of each project (Project settings > Permissions). Permission changes can take a few minutes. Personal-scope repositories are not supported; organizations backed by a personal Microsoft account cannot host the service principal.
- After consent, Grok Build adds the service principal to the organization with a Basic access level (Organization settings > Users); reconnect as an organization administrator or free a Basic seat if that fails.
- Reviews trigger as pull requests open and update, or on demand by commenting `cursor review` or `bugbot run` (comment triggers need an Azure DevOps sign-in address that matches a Grok Build account in the owning team).
- Author filtering: turn off Run for All Authors, then Only Review PRs by... or Skip PRs by...; the list takes Azure DevOps sign-in addresses such as `taylor@contoso.com`, not usernames.
- Not available on Azure DevOps: Auto-Enable for New Repositories, Automatically Learn Rules, personal Bugbot settings, and Autofix.
- Build status context is `cursor-bugbot/review`; if made a required branch policy, set Reset conditions to Reset status whenever there are new changes.
- Migration from the earlier per-repository setup (before August 2026) is automatic when you turn the repository on again; manual cleanup means deleting the Web Hooks subscriptions delivering to `https://api2.cursor.sh/azure_devops_webhook` under Project settings > Service hooks.
- `*.visualstudio.com` URLs must be replaced with the `dev.azure.com` URL; SSH remotes (`ssh.dev.azure.com`, `vs-ssh.visualstudio.com`) are converted when starting a Cloud Agent from a local checkout.
- Troubleshooting: if repositories are missing, confirm `dev.azure.com` hosting and account access, and reconnect; if a Cloud Agent cannot open a pull request, check connection, branch and PR permissions, and branch policies; Azure DevOps Server URLs are rejected; if Bugbot does not review, confirm the repository toggle, a Grok Build team repository, service principal membership in Project Administrators, and sign-in-address author filters; comment triggers need matching sign-in addresses; personal Bugbot settings do not apply (use repository settings); a required status staying green needs the Reset conditions setting above.
- Cursor names (service principal, domains) appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/azure-devops (retrieved 2026-12-07)

## Related

- [GitHub](./github.md)
- [Bitbucket](./bitbucket.md)
