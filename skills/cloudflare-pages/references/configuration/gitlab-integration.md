---
source: https://developers.cloudflare.com/pages/configuration/git-integration/gitlab-integration/
---

# GitLab integration

Pages GitLab features (commit statuses, preview URLs, commit-message skips) and managing the authorized application.

## Signature / Usage

Skip a deployment by prefixing the commit message (not case sensitive):

```txt
[CI Skip], [CI-Skip], [Skip CI], [Skip-CI], [CF-Pages-Skip]
```

Manage or revoke the application at the GitLab Authorized Applications page:

```txt
https://gitlab.com/-/profile/applications
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | setting | first branch pushed | Change under **Settings** > **Build** > **Branch control** > **Production branch**. |
| Preview branch | setting | — | Choose which preview branches deploy. |
| Commit status | feature | — | Shown next to a commit or under **Build** > **Pipelines**; select it to see the preview URL. Absent when a build is skipped. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- Authorizing gives Pages access to the organizations, groups and namespaces your GitLab account can reach; access to those is managed in GitLab. Signing in grants access to all repositories on the account and, for a multi-user Cloudflare account, other members can deploy them. The **Maintainer** role or higher is required.
- Revoke by selecting **Revoke** on the application (**Cloudflare Pages**, or **Cloudflare Workers**) in Authorized Applications. The application is shared between Workers and Pages; revoking disables new builds for both, previous deployments keep being served.
- Reinstall: **Revoke** the installation if it exists, then in **Workers & Pages** select **Create application** (if prompted), the link at the bottom of the page to continue to Cloudflare Pages (**Get started** or **Continue to Pages**), and **Import an existing Git repository** > **GitLab** tab > **+ Add account** > **Authorize**; retry the deployment.
- Source: https://developers.cloudflare.com/pages/configuration/git-integration/gitlab-integration/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Git integration](./git-integration.md)
- [Git integration troubleshooting](./git-integration-troubleshooting.md)
- [GitHub integration](./github-integration.md)
