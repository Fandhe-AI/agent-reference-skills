---
source: https://docs.grok.com/build/agents-window/integrations/gitlab
---

# GitLab

Connects GitLab repositories for Cloud Agents and Bugbot. Requires a paid GitLab plan (Premium or Ultimate) because project access tokens are not available on GitLab Free.

## Signature / Usage

GitLab Self-Hosted (requires a Teams or Enterprise plan): add these IP addresses to your allowlist (recommended):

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

GitLab.com setup (requires Grok Build admin access and GitLab maintainer access): Integrations in the dashboard (https://grok.com/dashboard/integrations) > Connect (or Manage) next to GitLab > follow the installation flow > Manage > Sync Repos.

## Notes

- GitLab Self-Hosted application: create an application in your instance (Instance level preferred) with redirect URI `https://cursor.com/gitlab-connected`; set Trusted `true`, Confidential `true`, Scopes `api` and `write_repository`; you receive an Application ID and Secret. Register under Integrations > Advanced > GitLab Self-Hosted with the hostname, Application ID, and Secret, optionally an External Host (for example a load balancer), then Connect and Sync Repos.
- With an External Host, API requests (including merge requests), OAuth token requests, and Cloud Agent git clones and pushes go to it; the sign-in page still uses the instance hostname.
- Networking: secure inbound access from Grok Build and outbound access for webhooks. `/oauth/token` and `/api/v4/personal_access_tokens/self` may redirect only within the same scheme, host, and port, up to 5 redirects.
- Disconnect: GitLab.com uses Disconnect personal; self-hosted uses Delete instance (removes OAuth credentials, webhook secret, service account and user tokens, and created webhooks; Bugbot repository settings, team settings, and learned rules are kept).
- Advanced networking (Enterprise): AWS PrivateLink or Cloudflare Tunnel (Grok Build creates and owns the tunnel; no Cloudflare account needed).
- Commit author: Cloud Agents commit as the bot user of the project access token (needs Maintainer access); otherwise they fall back to `Cursor Agent <cursoragent@cursor.com>`, which push rules requiring a GitLab user author reject.
- Protected Git scopes lock a GitLab group or namespace to your Grok Build organization (requires GitLab Owner role).
- Cursor names appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/gitlab (retrieved 2026-12-07)

## Related

- [GitHub](./github.md)
- [Bitbucket](./bitbucket.md)
