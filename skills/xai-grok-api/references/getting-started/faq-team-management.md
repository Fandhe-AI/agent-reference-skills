---
source: https://docs.grok.com/developers/faq/team-management
---

# FAQ - team management

Teams and roles: creating, renaming and deleting a team, managing members, and automatic joining by email domain.

## Signature / Usage

### What are teams?

Teams are the level at which SpaceXSI tracks API usage, processes billing, and issues invoices.

- If you’re the team creator and don’t need a new team, you can rename your Personal Team and add members instead of creating a new one.
- Each team has **roles**:
  - **Admin**: Can modify team name, billing details, and manage members.
  - **Member**: Cannot make these changes.
  - The team creator is automatically an Admin.

### Which team am I on?

When you sign up for SpaceXSI, you’re automatically assigned to a **Personal Team**, which you can view the top bar of [Grok Console](https://console.x.ai).

### How can I manage teams and team members?

#### Create a team

1. Click the dropdown menu in the Grok Console.
2. Select **+ Create Team**.
3. Follow the on-screen instructions. You can edit these details later.

#### Rename or describe a team

Admins can update the team name and description on the [Settings page](https://console.x.ai/team/default/settings).

#### Manage team members

Admins can add or remove members by email on the [Users page](https://console.x.ai/team/default/users).

- Assign members as **Admin** or **Member**.
- If a user is removed, their API keys remain with the team.

#### Delete a team

> [!WARNING]
>
> Deleting a team removes its prepaid credits.

To permanently delete a team:

1. Go to the [Settings page](https://console.x.ai/team/default/settings).
2. Follow the instructions under **Delete Team**.

### How to automatically add users to team with my organization's email domain?

Admins can enable automatic team joining for users with a shared email domain:

1. Go to the [Settings page](https://console.x.ai/team/default/settings).
2. Add the domain under **Verified Domains**.
3. Add a `domain-verification` key to your domain’s DNS TXT record to verify ownership.

Users signing up with a verified domain email will automatically join the team.

### Related response

Snippet taken from https://docs.grok.com/developers/rest-api-reference/inference/other (`GET /v1/api-key`, response fields that identify the team; other fields omitted).

```json
{
  "name": "My API Key",
  "team_id": "5ea6f6bd-7815-4b8a-9135-28b2d7ba6722",
  "team_blocked": false
}
```

## Notes

- Figures on the source page are not reproduced; tracking parameters were removed from links.
- Source: https://docs.grok.com/developers/faq/team-management (retrieved 2026-12-23)

## Related

- [FAQ - general](./faq-general.md)
