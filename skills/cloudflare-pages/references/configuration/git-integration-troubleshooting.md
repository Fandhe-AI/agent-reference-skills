---
source: https://developers.cloudflare.com/pages/configuration/git-integration/troubleshooting/
---

# Troubleshooting builds

Meaning and fix for the Git integration banners shown on a Pages project's Deployments page.

## Signature / Usage

GitHub installation settings to check or unsuspend the app:

```txt
https://github.com/settings/installations
https://github.com/organizations/<YOUR_ORGANIZATION_NAME>/settings/installations
```

Reconnect a GitHub repository with the `cf` CLI (after a transfer; see Notes for prerequisites). Save the project settings first (keep `pages-project.json` private; it can contain environment variables):

```sh
PROJECT=my-pages-project
cf pages get "$PROJECT" > pages-project.json
```

Copy the `source` object into `pages-source.json`, keep the branch, path, and automatic deployment settings you want, set `config.owner` and `config.repo_name`, and copy `owner.id` to `config.owner_id` and `id` to `config.repo_id` (both quoted; look up the repository with the GitHub REST API). Example for a project without a connected repository (replace the owner, repository, IDs, and production branch; review before connecting):

```json
{
  "type": "github",
  "config": {
    "owner": "new-owner",
    "owner_id": "12345678",
    "repo_name": "my-repository",
    "repo_id": "23456789",
    "production_branch": "main",
    "deployments_enabled": true,
    "production_deployments_enabled": true,
    "preview_deployment_setting": "all",
    "preview_branch_includes": [],
    "preview_branch_excludes": [],
    "path_includes": ["*"],
    "path_excludes": [],
    "pr_comments_enabled": true
  }
}
```

Disconnect the old repository (skip if none is connected; prompts for confirmation, add `--force` in a non-interactive script), connect, then deploy (the connect command does not start a deployment on its own; replace `main` with your branch):

```sh
cf pages source disconnect "$PROJECT"
cf pages source connect "$PROJECT" --body "$(cat pages-source.json)"
cf pages deployments create "$PROJECT" --branch main
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| This repository is being used for a Cloudflare Pages project on a different Cloudflare account. | banner (project creation) | — | One repository cannot be used by separate Cloudflare accounts; delete the Pages projects using it in the other accounts. |
| This project is disconnected from your Git account, this may cause deployments to fail. | banner | — | Reinstall the Git integration (GitHub or GitLab reinstall steps); contact support if it persists after reinstalling. |
| Cloudflare Pages is not properly installed on your Git account, this may cause deployments to fail. | banner | — | GitHub: error `8000010` can mean Pages could not verify the linked GitHub App installation or your GitHub user cannot access it; sign in with an account that can access the repository and check that **Cloudflare Workers & Pages** is installed with **Repository access** including the repository. Install the app if missing; reconnect the repository if the installation changed. GitLab: reinstall the integration. Contact support if it persists. |
| The Cloudflare Pages installation has been suspended, this may cause deployments to fail. | banner | — | In GitHub installation settings select **Configure** on **Cloudflare Workers and Pages** > scroll to the bottom > **Unsuspend**. |
| The project is linked to a repository that no longer exists, this may cause deployments to fail. | banner | — | Deleted: create a new project with a different repository. Transferred (GitHub): reconnect the existing project to the transferred repository or a replacement (see Reconnect a GitHub repository in Notes). Transferred (GitLab): transfer it back or create a new project. |
| The repository cannot be accessed, this may cause deployments to fail. | banner | — | In installation settings > **Configure** on **Cloudflare Workers and Pages**, make sure the repository is under **Repository access**. |
| There is an internal issue with your Cloudflare Pages Git installation. | banner | — | GitHub: error `8000011` can mean your Cloudflare account has no link to the repository owner's installation, or GitHub no longer recognizes the linked installation; authorize the app, check the installation and **Repository access**, then finish connecting the repository. GitLab: reinstall the integration. Contact support if it persists. |
| GitHub/GitLab is having an incident and push events to Cloudflare are operating in a degraded state. | banner | — | Check the GitHub or GitLab status page and retry later. |
| Organization repository selection does not advance on GitHub (project creation) | symptom | — | In GitHub organization settings go to **Third-party Access** > **GitHub Apps** > **Cloudflare Workers and Pages** > **Configure**, update the **Repository access** list and **Save**, then reconnect in Cloudflare. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- Reinstall steps are on the GitHub and GitLab integration pages.
- Reconnect a GitHub repository (dashboard): in the Pages project go to **Settings** > **Build**, under **Git repository** select **Disconnect** and confirm (skip if the project shows **Connect**), then select **Connect**, choose the account or organization and repository, check the production branch and build settings, and select **Connect**; the dashboard starts a new deployment. After a transfer, linking the new owner's installation to your Cloudflare account does not update the existing project's Git connection, and disconnecting pauses automatic deployments from Git.
- The `cf` CLI route works only if your Cloudflare account already links to the repository owner's GitHub App installation and you have authorized the app with your GitHub user; with error `8000011` (missing or stale installation link) or `8000124` (GitHub authorization required) use the dashboard. Set `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN` (a user API token with **Cloudflare Pages: Edit** from the user who authorized GitHub). The `cf` commands are reproduced from the official page; no `cf` binary was available here to check them against `--help` (see Cloudflare's `cf` docs, https://developers.cloudflare.com/cf/get-started/).
- For a transferred GitLab repository, transfer it back to the original owner or create a new project; for a deleted one create a new project with a different repository.
- Check the project dashboard for SCM installation warnings when deployments fail.
- Source: https://developers.cloudflare.com/pages/configuration/git-integration/troubleshooting/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [GitHub integration](./github-integration.md)
- [GitLab integration](./gitlab-integration.md)
- [Git integration](./git-integration.md)
- [Debugging Pages](./debugging-pages.md)
