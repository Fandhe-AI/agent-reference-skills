---
source: https://docs.grok.com/build/agents-window/enterprise/organizations
---

# Organizations

Organizations are the top-level container for Enterprise customers. They sit above teams and give one place to manage shared identity, administration, organization-wide settings, and (merged from the `pooled-usage` page) a shared usage pool.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (the page links the Organization API for org-level automation; move a user to a team):

```bash
curl -X POST https://api.cursor.com/organizations/team-memberships/sync \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "organizationId": "org_abc123",
    "users": [
      { "userId": 12345, "destinationTeamId": 7 }
    ]
  }'
```

### Organizations model

An Organization can include multiple teams (departments, business units, regions, roles). Each team defines its own membership, roles, usage views, privacy settings, and usage controls; the Organization adds shared identity, administration, and org-wide settings. Each Organization has a default team that acts as a stable home team for login and routing. Users can belong to multiple teams in the same Organization with a different role in each.

### Identity model

- **Single sign-on**: org-level SSO is the recommended model for one login setup across the company; team-level SSO stays supported.
- **Directory sync with SCIM**: at the organization level, SCIM syncs directory groups and membership into Grok Build. Enable push group provisioning in your identity provider. Each identity provider connection has a **SCIM Directory** section in the Organization's **Settings**; select **Sync Directory** to register it. Admins choose which directory groups to sync in as Organization Groups. **Auto Add Users to Root Team** defaults on; turn it off when group-to-team mappings should control team membership. An identity provider connection supports one SCIM directory.
- **Consolidate team identity providers**: open the Organization's **Settings**, find the team identity provider under **Identity provider**, and select **Merge into default IDP** from the **⋯** menu on its card. A confirmation dialog checks prerequisites (for example disconnecting SCIM on the team identity provider first, or verifying the default provider's SSO covers the users being moved) and the merge can't be undone. The merge runs in the background (a **Merging…** badge shows; settings are locked until it completes). Merging is optional; keep a separate team identity provider when a team needs its own (for example its own Okta instance).

Identity model after consolidation: (1) each team's own identity provider consolidates into one organization identity provider handling SSO and one SCIM directory; (2) it syncs directory groups into Organization Groups; (3) a linked team can keep its own identity provider and contribute a second SCIM directory whose groups also sync into Organization Groups; (4) Organization Groups map to teams, which sets each team's members and roles.

### Pooled usage

Pooled usage gives an Enterprise team a shared usage pool instead of fixed per-user allocations. The team commits to a total usage amount for the contract period; all members share the pool, and usage is tracked cumulatively across the contract term (not month by month). Dynamic Spend Limits (scale with team size) and Spend Alerts (email at configurable thresholds) give governance while the shared pool remains the primary budget constraint. Only admins can adjust pooled usage settings (see the Dashboard). With organization-pooled billing, teams can draw from a shared committed pool.

## Options / Props

### How limits and permissions combine

Users can pick up settings such as spend limits and allowed models from Organization Groups and Team directory groups at once; Grok Build reconciles them most-permissive-wins. If a user is in an organization-level group and a team, the higher of the two spend limits is used.

| Layer | What it controls | How multiple sources combine |
| --- | --- | --- |
| Team default | Baseline per-user spend caps | Used only when nothing more specific is set |
| Per-user on team | Override for one user | Wins over team defaults and directory group settings |
| Directory Group(s) | SCIM-synced spend caps and team policies | Spend limits use the highest value; policy behavior is generally most permissive |
| Organization Group(s) | Org-level allowances and policy | Across org groups, highest value applies; compared with team baseline, highest value applies |

Work bottom-up from least to most permissive: set the strictest defaults at the team level, then use Organization Groups to give specific cohorts more permissive settings.

## Notes

- Usage is tracked at the team level for day-to-day reporting.
- Groups: Organization Groups organize users across teams into org-wide cohorts; mapping a group to a team keeps that team's members and roles aligned with the cohort.
- Roles: org admins manage organization settings, membership, shared identity configuration, and can view the Organization's teams; team admins and owners manage their own teams. Team admin access doesn't grant org admin access. On every linked team, org admins can still manage Team MCP servers and team plugin variables, the same as team admins.
- Spend limits and alerts are documented at https://docs.grok.com/x-subscription/spending-caps.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/organizations and https://docs.grok.com/build/agents-window/enterprise/pooled-usage (retrieved 2026-12-07)

## Related

- [Organization groups](./organization-groups.md)
- [Identity and access management](./identity-and-access-management.md)
- [SCIM provisioning](../account/scim.md)
- [Team Admin API](../account/admin-api.md)
- [Billing groups](../account/billing-groups.md)
- [Organization API overview](../account/organization-api-overview.md)
