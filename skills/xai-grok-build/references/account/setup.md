---
source: https://docs.grok.com/build/agents-window/account/teams/setup
---

# Get started with Teams

Grok Build works for individuals and teams. The Teams plan provides SSO, team management, access controls, and usage analytics.

## Signature / Usage

Network setting for proxies or VPNs that block HTTP/2 (Grok Build Settings > Network):

```text
HTTP Compatibility Mode
HTTP/1.1
```

Create a team: (1) new users visit cursor.com/team/new-team; existing users click Upgrade to Teams on the dashboard; (2) choose a team name and billing cycle; (3) invite members (user counts are prorated; optionally opt in to domain matching in team settings at https://grok.com/dashboard/workspace-settings); (4) optionally enable SSO.

## Notes

- Billing is per active user, not seats. New members are charged pro rata; if a removed user has used credits, their seat stays occupied until the end of the billing cycle. The renewal date stays the same.
- Teams need at least one paid member. To manage without a license, set yourself as an Unpaid Admin (set up, invite a member, then change your role before billing).
- Grok Build uses HTTP/2 by default; some proxies and VPNs (for example ZScaler) block it, so set `HTTP Compatibility Mode` to `HTTP/1.1`.
- Corrected from the official docs: the source spells it "ZScalar".
- MDM: download links are at cursor.com/downloads; instructions exist for Omnissa Workspace ONE, Microsoft Intune (Windows and Mac), and Kandji MDM.
- On a Teams plan a Grok Build account belongs to one team at a time; in an Enterprise Organization you can belong to multiple teams with a different role in each.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/setup (retrieved 2026-12-07)

## Related

- [SSO](./sso.md)
- [Team pricing](./pricing.md)
- [Team members and roles](./members.md)
- [Team dashboard](./dashboard.md)
