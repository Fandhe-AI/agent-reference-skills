---
source: https://docs.grok.com/build/agents-window/account/teams/pricing
---

# Team pricing

Two business plans: Teams and Enterprise (Custom). On The X Subscription, Teams is priced per seat (Premium $30, Super $100, Ultra $200 per user per month), with the same prices and weekly usage as the matching individual plans. Teams suits self-serve customers; Enterprise adds priority support, pooled usage, invoicing, SCIM, and advanced security controls.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/account/teams/admin-api#get-spending-data (Get spending data in the Admin API; the page says per-member spend is available through it):

```bash
curl -X POST https://api.cursor.com/teams/spend \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "searchTerm": "alex@company.com",
    "page": 2,
    "pageSize": 25
  }'
```

## Options / Props

| Seat | Price | Notes |
| --- | --- | --- |
| Premium | $30/user/mo | Premium weekly usage pool |
| Super | $100/user/mo | Super weekly pool, 3.75x Premium |
| Ultra | $200/user/mo | Ultra weekly pool, 12.5x Premium |
| Free | $0/user/mo | Any Member or Admin; no team usage allowance (usage draws from the member's personal plan or the small free allowance); assigned through email invites or the Seat menu, not invite links |

| Capability | Individual | Teams | Enterprise |
| --- | --- | --- | --- |
| Centralized billing | | Yes | Yes |
| Usage spend controls | Personal limits | Team limits | Pooled usage + admin-only controls |
| Billing groups | | | Yes |
| Team usage analytics | | Analytics dashboard | Analytics dashboard, AI Code Tracking API, Conversation Insights |
| SSO (SAML/OIDC) | | Yes | Yes |
| SCIM provisioning | | | Yes |
| Audit logs | | | Yes |
| Service accounts | | | Yes |
| Team marketplaces | | 1 | Unlimited (off-by-default community plugin import; admin-only edits; SCIM access gating) |
| Privacy Mode | User choice | Enforce org-wide | Enforce org-wide |
| Agent Sandbox Mode | Yes | Yes | Enforce org-wide |
| Repository blocklist, model access restrictions, auto-run / browser / network controls | | | Yes |
| Support | Community and standard | Community and standard | First human response 8 hours (critical), 24 hours (standard) |

## Notes

- Included usage: each paid seat has its own weekly pool for first-party models (Grok 4.7, Grok 4.6, Grok 4.5, Composer 2.5), shared with Grok; pools aren't shared or transferable and refresh weekly. Third-party models aren't included and are billed at public list API prices plus the Grok Build Token Rate from the team's prepaid balance.
- Additional usage: third-party usage plus first-party usage after the weekly pool, paid from a shared prepaid balance via one-time top-ups or Auto Top-up. Capped by a monthly additional usage limit; paid usage stops when the balance is empty or the limit is reached. Manage under Additional usage credits at https://grok.com/dashboard/billing (admins only).
- Grok Build Token Rate: $0.25 per million tokens on input, output, and cached tokens of eligible third-party requests (including routed Balance/Intelligence picks and BYOK). Cost mode, first-party models, and third-party models whose cache-read price is strictly below $0.10 per million tokens across every tier are exempt.
- Active seats: billed per active paid seat; adding mid-cycle is pro-rated; upgrades apply immediately with a pro-rated difference, downgrades at period end; removing a member frees the seat; renewal date unchanged.
- Spending controls: one monthly additional usage limit for the team (none or fixed), a default per member, and per-member overrides.
- Legacy Teams seats: Standard ($40) and Premium ($120, 5x Standard) with two monthly pools and on-demand usage; existing teams can keep adding seats or move to The X Subscription at cursor.com/unify/team.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/pricing (retrieved 2026-12-07)

## Related

- [Legacy Grok Build plans](./legacy-cursor-plans.md)
- [Team Admin API](./admin-api.md)
- [Billing groups](./billing-groups.md)
