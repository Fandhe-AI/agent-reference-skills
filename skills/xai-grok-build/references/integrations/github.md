---
source: https://docs.grok.com/build/agents-window/integrations/github
---

# GitHub

The Cursor GitHub App connects repositories for Cloud Agents and Bugbot; on GitHub the app is still listed as Cursor.

## Signature / Usage

GitHub Enterprise Server: add these IP addresses to your allowlist (recommended):

```text
184.73.225.134
3.209.66.12
52.44.113.131
100.63.97.141
100.63.144.57
18.210.232.136
3.208.51.163
3.224.130.48
3.234.118.132
34.197.19.148
34.198.251.120
34.199.187.247
35.170.160.152
44.215.226.85
52.202.172.69
54.81.109.217
54.204.61.44
54.236.99.119
67.202.63.191
184.193.125.229
184.193.223.40
184.194.140.210
184.194.175.144
184.194.208.56
34.192.39.182
50.16.106.255
44.217.29.124
3.223.245.201
54.164.185.10
34.194.133.23
35.170.116.221
```

GitHub.com setup (requires Grok Build admin access and GitHub org admin access): Integrations in the dashboard (https://grok.com/dashboard/integrations) > Connect (or Manage) next to GitHub > choose All repositories or Selected repositories.

## Options / Props

App permissions:

| Permission                              | Purpose                                                                      |
| --------------------------------------- | ---------------------------------------------------------------------------- |
| **Repository access**                   | Clone your code and create working branches                                  |
| **Pull requests**                       | Create PRs and leave review comments                                         |
| **Issues**                              | Track bugs and tasks discovered during reviews                               |
| **Checks and statuses**                 | Report on code quality and test results                                      |
| **Actions and workflows**               | Monitor CI/CD pipelines and trigger CI re-runs from pull requests            |
| **Administration**                      | Read branch protection and required check rules to determine PR mergeability |
| **Custom repository roles**             | Determine user access levels so the correct merge and review options appear  |
| **Organization custom properties**      | Surface organization-defined repository metadata in filtering                |

## Notes

- Each GitHub App installation belongs to one Grok Build account or team; a second account connecting an owned installation fails with "GitHub installation is already connected to another Grok Build target." (GitHub Enterprise Server installations do not show this error). Exception: a team admin connecting an organization installation that a member of the same team connected personally moves it to the team. The first **Connect** from a Grok Build account only signs in with GitHub to link your account without installing the app.
- GitHub Enterprise Server: v3.8 or later recommended; requires GHES admin privileges and Grok Build team admin access. Register the Enterprise App from the GitHub Enterprise row (Manage apps) with the instance base URL and the owning Organization. For GitHub Enterprise Cloud with data residency use `https://<subdomain>.ghe.com` as the base URL. Proxies must allow authenticated GitHub REST and GraphQL API requests.
- Share an installation with another team in the same Organization via Share with another team (Grant access); the receiving team is billed for its usage; only one sharing team can have Bugbot on for a repository. **Revoke** also deletes that team's Bugbot settings for the installation's repositories.
- IP allow list: Cloud Agents send git traffic through the egress proxy only after Grok Build enables it for your team (contact support with the team ID). The proxy is only for multi-seat team plans (individual accounts, including a **Personal Team** on an individual plan, do not qualify), and other GitHub calls from the agent VM such as `gh` or API requests bypass it, so also allowlist the Cloud Agent egress ranges if agents make them. Recommended: enable "Enable IP allow list configuration for installed GitHub Apps" in the organization's Security settings. Otherwise add the proxy IPs from the Cloud Agent security-network page.
- Advanced networking (Enterprise): AWS PrivateLink or Cloudflare Tunnel; see Private Connectivity.
- Inside a Cloud Agent VM, `git` and `gh` use a narrower token that cannot dispatch or re-run workflows; add a personal access token as a personal secret named `GH_TOKEN` if needed.
- Protected Git scopes lock a GitHub organization to your Grok Build organization (requires GitHub organization owner or admin access).
- Troubleshooting: install the app with repository access; grant write access to pull requests; reinstall from github.com/apps/cursor if the app is not visible.
- Cursor names appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/github (retrieved 2026-12-24)

## Related

- [GitLab](./gitlab.md)
- [Bitbucket](./bitbucket.md)
- [Azure DevOps](./azure-devops.md)
