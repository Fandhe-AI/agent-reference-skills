---
source: https://docs.grok.com/build/agents-window/integrations/bitbucket
---

# Bitbucket

Connect Bitbucket Cloud repositories (public beta, `bitbucket.org`) to Cloud Agents and Bugbot, and Bitbucket Data Center repositories to Bugbot only.

## Signature / Usage

Bitbucket Data Center: add these Grok Build IP addresses to your inbound allowlist (recommended):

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
```

Bitbucket Cloud connect: Integrations in the dashboard (https://grok.com/dashboard/integrations) > Connect next to Bitbucket > authorize Grok Build. A Bitbucket workspace admin installs the Cursor app via Install Bitbucket app; a Grok Build team admin then links the workspace under Forge Apps > Cursor > Connect to Cursor.

## Options / Props

Identities (Bitbucket Cloud):

| Action | Bitbucket identity |
| --- | --- |
| Bugbot summary comments, inline comments, and build statuses | Cursor app  |
| Cloud Agent progress comments on pull requests | Cursor app |
| Git clone, branch push, commits, and pull request creation | The connected Bitbucket user |

Permissions (Bitbucket Cloud):

| Permission | Purpose |
| --- | --- |
| **Account** | Identify the connected Bitbucket user |
| **Repositories** | List, clone, and read repository content |
| **Pull requests** | Read pull request diffs and metadata |
| **Pull request write** | Create pull requests and post comments |
| **Webhooks** | Receive repository and pull request events |

## Notes

- Cloud setup has two parts with different roles: each developer connects their own Bitbucket account; a workspace admin installs the app (steps 1-4), a Grok Build team admin links it (steps 5-6). Bitbucket can take a few minutes to notify Grok Build after installation.
- Disconnect removes your personal OAuth connection; Disconnect Bitbucket app unlinks the workspace from the team (the app stays installed until a workspace admin removes it). A Grok Build team uses one workspace at a time; use Switch workspace to move.
- Bitbucket Data Center requires a Teams or Enterprise plan and supports Bugbot only (not Cloud Agents). Prerequisites: Grok Build team admin, a dedicated service account with an HTTP access token and repository admin access on each repository, and an incoming application link with Repositories Write permission. Register under Advanced > Bitbucket Data Center with the Bitbucket Browser URL, optional Outbound URL, Service Account Token, and the link's Client ID and Client Secret.
- On Data Center, Bugbot reviews automatically on open or update; comment commands such as `bugbot run` and `cursor review` do not run, and Bugbot Autofix is not supported.
- Advanced networking for instances without public inbound access (Enterprise): AWS PrivateLink or Cloudflare Tunnel (Google Private Service Connect is not currently supported), or a reverse proxy tunnel; contact a Grok Build representative.
- On Data Center the instance stays off until both the service account token and the application link are set; while off, Grok Build cannot list its repositories, run Bugbot, and it drops webhook deliveries. Disconnect by deleting the registered instance, then revoke the service account token.
- Troubleshooting: a missing workspace usually needs a retry of Connect to Cursor after a few minutes; linking requires a Grok Build team admin and a Bitbucket user with workspace access; Bugbot comments appear as the Cursor app only when the app is installed and linked; Cloud Agents need a connected personal account with read-write access on `bitbucket.org`; Data Center repository listing uses your own linked account (use Reconnect if expired); enabling Bugbot on Data Center needs a team admin, a service account token, application link client ID and secret, and repository admin access for the service account.
- Security Reviewer and Vulnerability Scanner support Bitbucket Cloud, not Data Center.
- Cursor names (app, Forge Apps) appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/bitbucket (retrieved 2026-12-07)

## Related

- [GitHub](./github.md)
- [GitLab](./gitlab.md)
