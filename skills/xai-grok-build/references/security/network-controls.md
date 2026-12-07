---
source: https://docs.grok.com/build/agents-window/security/network-controls
---

# Network controls

Two kinds of network controls: the IP allowlist limits where members can reach Grok Build from, and network access settings limit what agents can reach. Both are on the Security page of the organization or team dashboard. The IP allowlist and the team network access lists are available on Enterprise plans.

## Signature / Usage

Organization network blocklist file (plain UTF-8 text, one domain per line, imported under Network blocklist on the organization's Security page):

```text
# Phishing domains
example.com
*.example.net # covers example.net too
```

## Options / Props

| Control | Direction | What it limits |
| --- | --- | --- |
| Ingress IP Allowlist | Inbound | The addresses that can sign in to Grok Build and call it for your team |
| Network access control | Outbound | The destinations that agents can connect to |

### What an enforced IP allowlist applies to

- Sign-in (desktop app, web, TUI, mobile) and refreshing a session.
- The dashboard.
- API requests with a key or token that belongs to the team.
- Trusted issuer token exchanges, checked against the lists of the teams and organization of the member the token is for.
- Cloud Agents: starting and managing them, and calling an automation's own webhook URL.

A refused request returns `403` naming the address and team; an unreadable list returns `503` (retryable).

### Allowlist entry rules

- IPv4 and IPv6 addresses and CIDR ranges (for example `203.0.113.0/24`); no domain names.
- Up to 1,000 entries, each with an optional description.
- `0.0.0.0/0` and `::/0` are not allowed; turn the list off to allow every address.
- A list that is on but has no entries doesn't apply.

### Team agent network lists (Enterprise)

| List | Applies to | Effect |
| --- | --- | --- |
| Sandbox allowed destinations | Commands agents run in Grok Build and the legacy Cursor CLI (`cursor-agent`) | If you add any, agents can reach only these destinations |
| Blocked domains and IPs | The sandbox | Always blocked, even if allowed elsewhere; Cloud Agents don't use it |
| Cloud agent allowed destinations | Grok Build-hosted Cloud Agents | Applied at the egress proxy; an entry can allow a public IPv4 address or range on one port |

Cloud Agent network access policy: Allow all network access, Defaults + team allowlist, Team allowlist only (Enterprise). Lock network access policy applies the team setting to every member.

### Organization network blocklist limits

Up to 50,000 domains, up to 8 MB. Each domain also blocks its subdomains (a leading `*.` is optional). Plain domain names only (no schemes, paths, or underscores). A line starting with `#` is a comment (up to 200 characters; put a space before `#` for a trailing note). One invalid line rejects the whole file; each upload replaces the previous list.

## Notes

- Setup: under Ingress IP Allowlist add addresses (Paste Addresses for bulk, one address or CIDR per line), compare against your egress addresses, then turn on Limit access by IP address. A new list has Shadow mode on (still allows outside addresses); turn it off and confirm with Enforce to enforce for every member including you.
- Avoid lockout: the save is refused if it would block the address you're saving from; that check covers only the saving admin. Account for VPN egress, CI runners and scripts using team keys or service accounts, trusted issuer servers, and a second admin on a second network.
- Organization IP allowlist: replaces each team's own allowlist while on and enforced; team admins see it read-only. Origin has its own inbound allowlist.
- Agent network settings apply to the sandbox in Grok Build and the legacy `cursor-agent`, and to the egress proxy for Grok Build-hosted Cloud Agents; they don't configure the Grok Build Terminal UI (`grok`), which uses `[sandbox]` in `config.toml`. A command a member approves for full network access skips the team's lists; restrict run modes to stop that. Self-hosted machines use their own network, firewall, and proxy.
- Organization blocklist applies to Grok Bot computers and Grok Build-hosted Cloud Agents only for new, forked, and recreated agents; with all network access allowed, Cloud Agents match blocked sites by hostname (use Team allowlist only for a strict boundary).
- These controls are separate from firewall rules that let your network reach Grok Build (see Network configuration).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/network-controls (retrieved 2026-12-07)

## Related

- Network configuration (https://docs.grok.com/build/agents-window/enterprise/network-configuration; added to this skill in a later split PR)
- [Security overview](./overview.md)
- [Trusted issuers](./trusted-issuers.md)
