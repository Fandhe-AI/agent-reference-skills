---
source: https://docs.grok.com/build/agents-window/account/teams/members
---

# Members, roles, and seat types

Grok Build Teams use roles for permissions and seat tiers for usage limits.

## Signature / Usage

Dashboard actions named on the page (inline spans from the page):

```text
Invite Members
Invite Link
```

Add a member by email invitation (Invite Members, enter addresses), invite link (copy Invite Link), SSO (users auto-join on SSO sign-in), or domain matching (verified matching email domain, enabled in https://grok.com/dashboard/workspace-settings). Remove via context menu -> Remove; change role via context menu -> Change role; change seat tier from the member context menu or the Seat menu under Members at https://grok.com/dashboard.

## Options / Props

| Capability | Member | Admin | Unpaid Admin |
| --- | --- | --- | --- |
| Use Grok Build features | Yes | Yes | |
| Invite members | Yes | Yes | Yes |
| Remove members | | Yes | Yes |
| Change user role | | Yes | Yes |
| Admin dashboard | | Yes | Yes |
| Configure SSO/Security | | Yes | Yes |
| Manage Billing | | Yes | Yes |
| View Analytics | | Yes | Yes |
| Manage Access | | Yes | Yes |
| Set usage controls | Yes | Yes | Yes |
| Requires paid seat | Yes | Yes | |

| Seat | Price | Usage |
| --- | --- | --- |
| Premium | $30/user/mo | Premium weekly pool; Members or Admins |
| Super | $100/user/mo | Super weekly pool, 3.75x Premium; Members or Admins |
| Ultra | $200/user/mo | Ultra weekly pool, 12.5x Premium; Members or Admins |
| Free | $0/user/mo | No team allowance; assigned through email invites or the Seat menu, not invite links |

## Notes

- Roles: Members (full paid features; no billing or admin dashboard; see own usage), Admins (add or remove members, roles, SSO, top-ups and the monthly additional usage limit, team analytics), Unpaid Admins (admin capabilities without a paid seat; require at least one paid user on the team).
- Seat changes: upgrades are immediate with a pro-rated difference; downgrades apply at period end (pick the current tier again to cancel). Teams created before The X Subscription use Standard ($40) and Premium ($120, 5x Standard) seats.
- Invite links have a long expiration and anyone with the link can join; revoke regularly or use SSO or domain restrictions.
- Removing a member: if they used credits their seat stays occupied until the end of the billing cycle, with pro-rated credit on the next invoice. It removes team access only, not their Grok Build account or data. Deleting a team permanently deletes associated data. There must be at least one Admin and one paid member at all times.
- Org admins on a team show their team role and can be edited; turn on Show org admins to also list org admins not on the team (read-only Org Admin).
- Review members' API keys (Enterprise): Members on the API Keys page (https://grok.com/dashboard/api-keys), or View API keys from a member's context menu; lists members on verified domains, shows Last used, View audit logs, and revoke one or all keys (audit events `user_api_key` with action `revoke`). To block new personal keys turn off Allow personal API key creation in Team Settings (https://grok.com/dashboard/workspace-settings?section=security-and-automation); existing keys keep working until revoked.
- Domain settings (verified domain required; Team and Enterprise plans for teams not using SCIM): Domain matching, and Restrict invites to verified domains.
- Billing: each Member or Admin adds a billable seat, charged pro rata mid-cycle; unpaid admin seats aren't counted; renewal stays on the original signup date. Switching monthly to yearly saves 20% (https://grok.com/dashboard/billing, Upgrade Now); there is no switch from yearly to monthly mid-plan.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/members (retrieved 2026-12-07)

## Related

- [SSO](./sso.md)
- [Team pricing](./pricing.md)
- [API keys and service tokens](../security/api-keys.md)
- [Session management](../security/sessions.md)
