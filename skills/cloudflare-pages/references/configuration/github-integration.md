---
source: https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/
---

# GitHub integration

Pages GitHub features (preview URLs, commit-message skips, check runs) and managing the Cloudflare Workers & Pages GitHub App.

## Signature / Usage

Skip a deployment by prefixing the commit message (not case sensitive):

```txt
[CI Skip], [CI-Skip], [Skip CI], [Skip-CI], [CF-Pages-Skip]
```

GitHub App installation settings pages:

```txt
https://github.com/settings/installations
https://github.com/organizations/<YOUR_ORGANIZATION_NAME>/settings/installations
```

Authorized GitHub Apps page (revoke authorization to switch GitHub users):

```txt
https://github.com/settings/apps/authorizations
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | setting | first branch pushed | Change under **Settings** > **Build** > **Branch control** > **Production branch**. |
| Preview branch | setting | — | Choose which preview branches deploy; **Custom branches** includes or excludes branches. |
| Preview URLs | feature | — | A unique preview URL per pull request, updated on each push; not created for pull requests from forks. |
| Check runs | feature | — | Build status in GitHub check runs; absent when a build is skipped (CI Skip, build watch paths, branch controls). |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- The app is named **Cloudflare Workers and Pages** and is shared between Workers and Pages projects (the debugging page calls it **Cloudflare Workers and Pages** for GitHub).
- Adding the installation to an organization requires being an owner or having the GitHub Apps Manager role. A GitHub account should point to only one Cloudflare account; limit the app to **Only select repositories** that you build with Pages.
- Remove access to one repository via **Repository access**; remove all access with **Uninstall "Cloudflare Workers and Pages"**. New builds are disabled but earlier deployments keep being hosted. To only disable automatic builds, use "Disable automatic deployments" (see the Git integration page).
- Reinstall (when the repository cannot be accessed): open **Settings** > **Build** > **Manage** (under **Git Repository**), or open the installation settings above and find **Cloudflare Workers and Pages** > **Configure**; **Uninstall "Cloudflare Workers and Pages"**; then in **Workers & Pages** select **Create application** (if prompted), the link at the bottom of the page to continue to Cloudflare Pages (**Get started** or **Continue to Pages**), and **Import an existing Git repository** > **+ Add account** > **Install & Authorize**; retry the deployment.
- Install and authorize are separate steps on separate GitHub settings tabs. Installing gives Cloudflare access to repositories on a GitHub account or organization (done by an owner or a GitHub App manager; choose **All repositories** or **Only select repositories**; find it under Installed GitHub Apps; undo with **Configure** > **Uninstall**). Authorizing tells Cloudflare who you are on GitHub, once per person who connects a repository (find it under Authorized GitHub Apps; undo with **Revoke**). To install on another account or organization, select **Add GitHub account** when you connect a repository.
- Repository access: when connecting a repository you only see the GitHub accounts and repositories your own GitHub user can access. The first connection sends you to GitHub to authorize the app, even if someone else on your Cloudflare account already connected GitHub. The account list shows your own account and organizations where you can access at least one repository and the app is installed; accounts of other users are not listed even if they gave you access to one of their repositories. Existing repository connections keep building. To switch GitHub users, revoke the app on the Authorized GitHub Apps page and connect again.
- Source: https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/ (fetched 2026-12-23, cloudflare-docs 41582ade5)
- One repository can feed several projects (monorepo), each with its own check run.
- Pages Git integration supports SHA-1 Git repositories only. For SHA-256 repositories, see the workarounds in [Known issues](../platform-howto/known-issues.md).
- This page calls the skip flags a commit message prefix, while the branch deployment controls page says the message contains a skip directive; both are kept as written.

## Related

- [Git integration](./git-integration.md)
- [Git integration troubleshooting](./git-integration-troubleshooting.md)
- [Preview deployments](./preview-deployments.md)
- [Monorepos](./monorepos.md)
