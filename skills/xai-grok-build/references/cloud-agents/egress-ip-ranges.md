---
source: https://docs.grok.com/build/agents-window/cloud-agent/security-network
---

# Egress IP ranges

Cloud Agents make network connections from specific IP address ranges when accessing external services, APIs, or repositories.

## Signature / Usage

The IP ranges are available via a JSON API endpoint:

Adapted (not in the official docs): the source writes the relative docs path `/build/agents-window/ips.json`, which `curl` cannot resolve; the command uses the full URL on the docs host.

```bash
curl https://docs.grok.com/build/agents-window/ips.json
```

Response format:

```json
{
  "version": 1,
  "modified": "2025-09-24T16:00:00.000Z",
  "cloudAgents": {
    "us3p": ["100.26.13.169/32", "34.195.201.10/32", "..."],
    "us4p": ["54.184.235.255/32", "35.167.37.158/32", "..."],
    "us5p": ["3.12.82.200/32", "52.14.104.140/32", "..."]
  },
  "gitEgressProxy": ["184.73.225.134/32", "3.209.66.12/32", "52.44.113.131/32"]
}
```

Git egress proxy addresses:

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

Origin IPs (additional, when used alongside Origin):

```text
34.192.39.182
50.16.106.255
44.217.29.124
3.223.245.201
54.164.185.10
34.194.133.23
35.170.116.221
```

## Options / Props

| Field | Description |
| :--- | :--- |
| `version` | Schema version number for the API response |
| `modified` | ISO 8601 timestamp of when the IP ranges were last updated |
| `cloudAgents` | Object containing IP ranges, keyed by cluster |
| `gitEgressProxy` | IP addresses used by the git egress proxy |

## Notes

- Adapted from the official docs: the source links the JSON endpoint as `/build/agents-window/ips.json` and runs `curl /build/agents-window/ips.json`; the example uses `https://docs.grok.com/build/agents-window/ips.json` (returns `application/json` with `version`, `modified`, and `cloudAgents` ranges, checked 2026-12-08).
- Source: https://docs.grok.com/build/agents-window/cloud-agent/security-network (retrieved 2026-12-07)
- Ranges are in CIDR notation. They may be used to clone and push to remote repositories (unless using the git egress proxy), download packages, call external APIs, and access web resources.
- These addresses change from time to time; don't use an IP allowlist as your primary security mechanism; monitor the JSON endpoint regularly if you must use them.
- The git egress proxy routes all git traffic through a narrower set of IPs and works across GitHub, GitLab, Azure DevOps, and Bitbucket. Only git traffic uses it; other requests (including GitHub API calls and `gh`) come from the Cloud Agent ranges. For git hosts use the IP allow list configuration on the GitHub integration page (https://docs.grok.com/build/agents-window/integrations/github#ip-allow-list-configuration).
- The 21 addresses from `100.63.97.141` through `184.194.208.56` are allocated but not yet serving traffic; published ahead of time and not yet returned by the API endpoint.
- Origin IPs are stable; teams using IP allow lists get advance notice before any change.

## Related

- [security-network.md](./security-network.md)
- [private-connectivity.md](./private-connectivity.md)
