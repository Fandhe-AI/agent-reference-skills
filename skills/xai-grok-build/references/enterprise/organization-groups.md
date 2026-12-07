---
source: https://docs.grok.com/build/agents-window/enterprise/organization-groups
---

# Organization groups

Organization Groups are org-level cohorts in Grok Build Enterprise (such as Engineering, Contractors, or Pilot Users). Members can come from any team in your Organization, and a user can belong to many groups. Groups apply settings to a cohort and power teams (map a group to a team and membership and roles follow the cohort).

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (the page links its Organization API group routes; create a manual group):

```bash
curl -X POST https://api.cursor.com/organizations/groups \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Engineering"
  }'
```

### Set up SCIM-synced groups

A SCIM-synced group mirrors a directory group from your identity provider. Your identity provider decides who belongs; Grok Build decides what the group can do.

1. Connect SCIM: connect your identity provider and enable push group provisioning. At the organization level, each identity provider connection has a **SCIM Directory** section in the Organization's **Settings**; select **Sync Directory** to register that connection's directory. An identity provider connection supports one SCIM directory; an Organization can draw from more than one directory when linked teams run their own identity providers. Teams that set up their own identity providers first can be consolidated into one organization identity provider.
2. Open **Organization -> Groups** from your profile menu, then select **Add**.
3. Name the group, set **Type** to **Synced**, and pick the **Directory group** to sync from.
4. Configure spend limits, model access, and agent controls on the group's settings page.

To create a manual group instead, set **Type** to **Manual**; admins manage membership in the dashboard, by CSV import, or through the Organization API. To connect an existing group to SCIM later, open the group's **Settings** and select **Connect** next to **SCIM directory group**.

### Manage members

Open a group and select **Members**. Manual groups: add existing Organization members, import by CSV, move members to another group, remove members, search and sort. SCIM-synced groups: the member list is read-only; manage membership in your identity provider.

### Map a group to a team

Map an Organization Group (manual or SCIM-synced) to a team as a membership source. When you create a team, set **Membership Type** to **Synced**, then add one or more groups under **Membership sources**. The team's members are the union of the listed groups. To drive a team from a directory group, sync that directory group into an Organization Group first, then map the group.

## Options / Props

### Auto-run and smart auto: how team and group values combine

When the team and a group both define the same Auto-run setting, Grok Build merges each field independently. Inactive policies don't participate: if the team policy is disabled and the group policy is active, the group policy applies.

| Setting | How team and group values combine |
| --- | --- |
| Run modes | Union. A mode is available if either level enables it: Allowlist, Auto-review, or Run Everything. |
| Terminal command allowlist | Union with deduplication. Commands allowed by either level are allowed. |
| Delete File Protection | Enabled if either level enables it. |
| Browser Protection | Enabled if either level enables it. |
| Sandboxing Mode | Loosest setting wins. `disabled` beats `enabled`, so sandboxing applies only when both levels enable it. |
| Sandbox Networking | Loosest setting wins. `user_controlled` beats `always_disabled`, so networking is always disabled only when both levels set `always_disabled`. |
| Sandbox Git Access | Same as Sandbox Networking: `user_controlled` beats `always_disabled`. |
| Read Access | Loosest setting wins. `System` beats `Workspace`, and a level with Read Controls off doesn't vote. Under `Workspace`, Read Allowlists are unioned, and user extensions stay on unless every `Workspace` level turns them off. |

### How group and team settings combine

| Setting type | How it resolves across groups and teams |
| --- | --- |
| Spend limits | The highest applicable per-user limit applies. |
| Model access | Union. Access is granted if the team or any group allows it. |
| Auto-run and Smart Auto | Field-by-field merge, with the loosest value winning per field. |
| Auto-review instructions | Group instructions replace team instructions for that user. |
| Team role | Set by group-to-team mappings, not by the merge rules above. |

## Notes

- Prerequisites: a Grok Build Enterprise plan with an Organization; org admin access (org admins create and manage groups; team admins don't, though they can select groups where a team control supports it such as marketplace access); for SCIM-synced groups, SCIM provisioning connected to your Organization.
- Organization Groups are separate from Billing Groups (which attribute spend for reporting) and from Team directory groups (which set spend and policy within one team).
- Synced groups: your identity provider owns membership (synced members are read-only); you own the settings (spend limits, model access, agent controls, team mappings never sync from your directory); you own roles (team roles come from the role set on the group-to-team mapping, not from identity provider role attributes).
- Deleting a group removes the group and its settings, not member accounts; members keep access granted by other groups, teams, or per-user settings. If the group is mapped to a team as a membership source, deletion works like removing the mapping.
- Spend limits: per-user monthly limit; with multiple groups or team limits, the highest applicable limit wins; a group limit lower than a more permissive team setting doesn't tighten access.
- Model access is a union with the team setting; groups cannot take away a model the team (or another group) already allows. BYOK controls stay on Team Settings → Models.
- Auto-review instructions are the exception to the field-wise merge: if a group defines instructions, they replace the team instructions for that user.
- Team marketplace access: team admins can restrict a team marketplace to selected groups under **Dashboard -> Plugins & MCPs**, then **Marketplace Settings -> Marketplace Access**. A marketplace stays scoped to its owning team; a marketplace with no selected groups is open to everyone in the team. Existing marketplaces using Team directory groups keep those assignments.
- How membership reconciles: once a team has at least one mapped group, sync manages its entire roster. Adds follow joining a mapped group; removals follow leaving (unless another mapped group still includes them); manual edits are disabled. If sync removes someone from their last team in the Organization, they leave the Organization too (members with an org-level role such as org admins keep access). Removing a mapping recalculates the roster; removing the last mapping removes no one and the team returns to manual management. With **Auto Add Users to Root Team** on, every synced user is added to the root team; turn it off when mappings should control membership.
- Team roles from mappings: a mapping can assign member, admin, or no role (turn on **Use groups to set role** in the team form). With a role on a mapping, sync enforces it and roles can't be changed from the dashboard; with none, members get the Member role and admins can change roles. A user in several groups mapped to the same team receives the highest role; an assigned role beats a mapping with no role.
- API: group routes use Organization API keys and `g_` ids (responses also return `grp_` `publicId`). Team directory groups are a different resource (`/teams/directory-groups`, `team_group_…` ids).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/organization-groups (retrieved 2026-12-07)

## Related

- [Organizations](./organizations.md)
- [Identity and access management](./identity-and-access-management.md)
- [Model and integration management](./model-and-integration-management.md)
- [Organization API: groups](../account/organization-api-groups.md)
- [SCIM provisioning](../account/scim.md)
- [Billing groups](../account/billing-groups.md)
