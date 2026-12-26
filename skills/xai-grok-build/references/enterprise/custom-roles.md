---
source: https://docs.grok.com/build/agents-window/enterprise/custom-roles
---

# Custom roles

Custom roles let an [Organization](./organizations.md) define its own roles next to the built-in ones. A custom role has a name, a level, and a set of scopes:

- A **team-level** role applies in the team where a member holds it.
- An **organization-level** role applies to the Organization's own pages. See [Organization-level roles](#organization-level-roles).

## Signature / Usage

### Who manages custom roles

| Task | Who can do it | Where |
| --- | --- | --- |
| Create, edit, duplicate, and delete roles | Org admins | **Members**, then **Roles**, in your Organization |
| Give a member a team-level role | Admins of that team, and org admins | The team's **Members** page |
| Give a member an organization-level role | Org admins | The Organization's **Members** page |

Roles belong to the Organization. A team-level role shows as **Team · Every team** in the **Roles** list, and every team in the Organization can assign it. An organization-level role shows as **Organization**.

### Built-in roles

The **Roles** list starts with four built-in roles, each marked **Built-in**:

| Built-in role | What it does |
| --- | --- |
| Organization admin | Configures the Organization and every team in it. |
| Organization member | A regular member of the Organization. Works in any team they're added to. |
| Team admin | Configures the team: its members, settings, usage, and integrations. |
| Team member | A regular member of the team. Uses everything the team has set up. |

Built-in roles can't be edited or deleted. To change what a team role allows, duplicate **Team member** or **Team admin** into a custom role, adjust the copy, and assign the copy to the people who need it.

### Create a custom role

1. **Open Roles**

   In the Grok Dashboard, open your Organization, select **Members**, then
   select [**Roles**](https://grok.com/dashboard/organization/members/roles).

2. **Duplicate a built-in role**

   Open the actions menu on the **Team member** or **Team admin** row and
   select **Duplicate**. The **Create role** dialog opens with the name
   filled in as a copy, **Level** set to **Team**, and the built-in role's
   permissions selected.

3. **Name the role**

   Set **Name** and, if you want, **Description**. Names are unique within
   the Organization.

4. **Choose scopes**

   Check the scopes the role allows. See [Supported scopes](#supported-scopes).

To start from an empty role instead, select **Create role** above the list. Set **Level** to **Team**, then use **Start from** to copy the permissions of a built-in role or another custom role, or skip it and check scopes yourself.

- A copy of a built-in role can carry permissions that aren't in the scope picker. The dialog lists them under **Other permissions**. They stay on the role and don't change what members can do.
- The **Roles** list shows each role's level, how many members hold it, and when it was last updated. Open a role to see each scope as **Allowed** or **Not allowed**.
- An Organization can have up to 500 custom roles.

#### Edit or delete a role

Open the actions menu on a custom role's row and select **Edit** or **Delete**. Edits apply to everyone who holds the role.

Deleting a role makes each member who holds it a Member. It can't be undone.

### Assign a custom role

Assign team-level roles from the team's [**Members**](https://grok.com/dashboard/members) page. Custom roles appear in every role menu under **Custom roles**, after the built-in roles.

#### One member

Open the role menu in the member's **Role** column and select the custom role.

#### Many members at once

1. **Filter by role**

   Open **Filter members** and, under **Role**, check the role the people
   hold today, such as **Member**. The list narrows to those members. Custom
   roles are in the same filter, so you can also list everyone who holds one.

2. **Select members**

   Check the box next to each member, or check the box in the table header to
   select everyone on the page. When the filter matches more members than the
   page shows, the header offers to select all of them, for example **Select
   all 32 members**.

3. **Change the role**

   Select **Change role**, choose the role under **Custom roles**, then
   select **Save**.

You can change up to 50 members at a time. If some members can't be changed, the dialog lists each one with the reason and changes the rest.

> [!NOTE]
>
> A member holds one role per team. Giving an admin a custom role replaces
> their admin role, and the dashboard warns you before you save. A team keeps
> at least one admin, so its last admin can't be given a custom role.

When a [group-to-team mapping](./organization-groups.md#set-team-roles-from-mappings) sets roles for a team, roles on that team can't be changed from the dashboard.

### Supported scopes

These scopes are for team-level roles. For organization-level roles, see [Organization scopes](#organization-scopes).

| Scope | What it allows | Level |
| --- | --- | --- |
| Manage cloud environments | Create, edit, rebuild, and delete the team's cloud environments, including their secrets. | Team |
| Manage team secrets | Create, edit, and delete the team's shared secrets for cloud agents and apps. | Team |
| Manage agent deployments | Deploy, stop, start, change, and delete the team's hosted agents, including their secrets and access. | Team |
| Manage apps | Publish, change, share, and unpublish apps on the team. | Team |
| Manage automations | Create, change, share, and delete the team's automations, members' private ones included. | Team |
| View Grok Bots | See every Grok Bot on the team, who can use it, and how it's set up. | Team |
| View member usage | See each member's usage and spend. | Team |
| View analytics | See team and per-member analytics. | Team |

A member with a team-level role has the access of a team Member, changed by the role's scopes:

- **View Grok Bots**, **View member usage**, **View analytics**, and **Manage automations** add access that Members don't have.
- **Manage automations** gives a member the access a team admin has to the team's [automations](https://docs.grok.com/build/agents-window/cloud-agent/automations#share), members' private ones and **Run as: Service account** included. It applies in the [Automations dashboard](https://cursor.com/automations) and, with the member's own API key, in the [Automations API](https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints#automations). A holder tests only the automations a Member can: their own and **Members can edit** ones. The automations page adds one limit: for a **Private** automation only its creator can change **Share** (see [automations.md](../cloud-agents/automations.md)).
- **Manage cloud environments**, **Manage team secrets**, **Manage agent deployments**, and **Manage apps** are access Members have by default. A custom role keeps each one only when the role includes it. The built-in **Team admin** and **Team member** roles keep all four.

### Organization-level roles

An organization-level role opens Organization pages in the Grok Dashboard to a member who isn't an org admin. It doesn't change what the member can do in a team, where they keep their team role.

#### Organization scopes

| Scope | What it allows | Level |
| --- | --- | --- |
| View groups | Open **Groups** and see the Organization's groups and their members. | Organization |
| Manage groups | Create, edit, and delete groups and their members. Pair it with **View groups**, which opens the **Groups** page. | Organization |
| View usage | Open **Usage** and see the Organization's usage and spend. | Organization |
| View audit logs | Open **Audit log** and read the Organization's audit logs. | Organization |
| Manage security settings | Open **Security** and change the Organization's [IP allowlist](../security/network-controls.md#organization-ip-allowlist), [network blocklist](../security/network-controls.md#organization-network-blocklist), agentic settings, and desktop local MCP connectors. | Organization |

Only organization-level roles offer **Manage security settings**. The role form lists it under **Security**.

The role form also offers a few more organization scopes, such as **Sync team memberships** and **View model access**. [Organization API](https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api) keys use those scopes. On a role, they don't add anything to the dashboard.

#### Create and assign an organization-level role

Org admins create an organization-level role on the same **Roles** page as a team-level one. Select **Create role** and leave **Level** set to **Organization**, or duplicate **Organization member**. A role's level can't be changed after you create it.

To assign the role, open the Organization's [**Members**](https://grok.com/dashboard/organization/members) page:

- To change one member, select the member's role in the **Role** column, choose the role under **Custom roles**, then select **Save**.
- To change many members at once, open **Filter members** to narrow the list by role, check the members, then select **Change role**. When the filter matches more members than the page shows, the header offers **Select all matching members**. You can change up to 50 members at a time.

A member holds one role in the Organization. Giving an org admin an organization-level role replaces their admin role, and the dashboard warns you before you save. The Organization's last admin can't be given a custom role.

### What every member keeps

A custom role never takes away the basics of membership. Whatever team-level role a member holds, they keep:

- The team's **Overview** page, with the team's name and their own membership.
- **My settings**, for their own profile and settings.
- Their own agent chats and runs.
- Their own usage and spend on the **Usage** page.
- Their own API keys, where the team lets members create them. A key acts as the member, so it can do no more than the member's role allows.
- The team's **Members** page, to see who is on the team. Changing roles and removing members stay with team admins.

To leave a team, a member asks a team admin to remove them, whatever role they hold.

Whatever organization-level role a member holds, they keep:

- The Organization's **Overview** page, which lists the teams they belong to.
- The Organization's **Members** page, to see who is in the Organization.
- **My settings**.

Every organization-level role includes **View members** and **View teams**, so the role form doesn't offer them as checkboxes.

### When a role doesn't include a scope

A member whose role leaves out the scope an action needs can't take that action. Grok Build refuses it. For example, a member whose role leaves out **Manage cloud environments** sees this when they try to edit a cloud environment, start a build, or change an environment's secrets:

```text
Your role on this team doesn't include "Manage cloud environments".
```

The view scopes work the same way. A member whose role leaves one out keeps what a team Member sees, and a page that needs the scope shows the message, such as `Your role on this team doesn't include "View Grok Bots".`

In an Organization, the navigation leaves out the pages a role doesn't open. An action the role doesn't cover is refused the same way:

```text
Your role in this organization doesn't include "Manage groups".
```

To give the member access, edit the role to include the scope, or assign them a role that has it.

## Options / Props

Use a custom role when **Team member** allows too little and **Team admin** allows too much. For example, a role with **View member usage** lets a finance partner see each member's usage on a team without becoming a team admin.

### Audit log

Creating, editing, and deleting a custom role, and giving a member one or removing it, each write an `authz_write` event to the Organization's [audit log](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#audit-logs). The dashboard shows them under **Members** as **Role or permission changed**. See [Custom role events](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#custom-role-events) for what each event records.

### Related docs

- [Organizations](./organizations.md)
- [Members, roles, and seat types](../account/members.md)
- [Organization groups](./organization-groups.md)
- [Identity and access management](./identity-and-access-management.md)

## Notes

- Source: https://docs.grok.com/build/agents-window/enterprise/custom-roles (retrieved 2026-12-23; the Manage automations scope re-checked 2026-12-26)

## Related

- [enterprise index](./README.md)
