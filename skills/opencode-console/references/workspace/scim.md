---
source: https://opencode.ai/docs/console/scim/
---

# Directory sync

Directory sync (SCIM 2.0) adds people to the workspace when you assign them in your identity provider, and removes their access when you unassign them. Roles stay managed in the Console.

## Signature / Usage

```text
https://opencode.ai/console/scim/v2
```

### Before you start

- Set up [SSO](./sso.md) for the workspace.
- [Verify](./sso.md) every email domain your people sign in with. Directory sync only adds people on a verified domain; invite anyone else from [Members](./members.md).

### Create a token

Only workspace owners can set up directory sync or create and revoke its tokens.

1. Open **Settings › Identity** and click **Set up directory sync**.
2. Copy the **SCIM base URL** and the token. The token is shown only once, so store it in a secrets manager.

Your identity provider sends the token on every request.

```text
Authorization: Bearer <token>
```

### Connect your identity provider

#### Okta

1. Add the **SCIM 2.0 Test App (Header Auth)** app.
2. Set the base URL, and enter `Bearer ` followed by the token in **API Token**.
3. Enable **Create Users**, **Update User Attributes**, and **Deactivate Users**. Leave **Import Groups** and password sync off.

#### Microsoft Entra ID

1. In your enterprise app, open **Provisioning** and set the mode to **Automatic**.
2. Enter the base URL as **Tenant URL** and the token as **Secret Token**.
3. Assign users and groups, then start provisioning.

#### Other providers

Use a SCIM 2.0 app with header token authentication, pointed at the base URL. Console supports the `/Users` and `/Groups` endpoints.

Assign one test person first. **Directory sync** shows **Connected to your identity provider** after the first request.

### What syncs

| In your identity provider | In the Console |
| --- | --- |
| Assign a person | Added as **Member**. Existing members keep their role. |
| Update a name | Profile updated. |
| Unassign or deactivate | Shown as **Deactivated**. Access is suspended, and personal API keys are revoked. |
| Reassign | Access restored. Revoked keys stay revoked. |
| Delete | Removed from the workspace. Their account and other workspaces are unaffected. |

- Directory sync can change a person's sign-in email only if the workspace has verified both the current and new domains. The change ends their existing sessions. Changing `userName` alone leaves the sign-in email unchanged.
- The last active owner cannot be deactivated or deleted.
- Go and Go Plus allow new members at no extra charge. On [Go Teams](../console/go-overview.md), adding or reactivating a member can incur a charge if their seat isn't already paid for.

### Groups

Push groups to tag their members, for example with Okta **Push Groups** or Entra group assignment. Assign the people before pushing their groups.

```text
Platform Admins  →  platform-admins
```

Owners and admins can open **Settings › Identity** and use **Directory groups** to choose which workspace group each directory group syncs to. Several directory groups can sync to the same workspace group. Open **Team › Groups** to manage the rules that apply to its members.

### Rotate the token

1. Click **New token** and install it in your identity provider.
2. Wait until the new token shows a last use.
3. Revoke the old token.

Revoking a token stops future updates but does not change existing members. Deleting the SSO connection revokes all tokens.

### SSO and directory sync

Creating a SCIM token pauses [automatic membership through SSO](./sso.md#automatic-membership). It resumes only when all tokens have been revoked and no SCIM users remain in the workspace. Deactivated users still count.

## Notes

- Source: https://opencode.ai/docs/console/scim/ (anomalyco/opencode tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- The SCIM token is shown only once; store it in a secrets manager and never commit it.
- Synced groups are what spend limits can target with the **Groups** scope (see [Budgets](./budgets.md)). The [Management API](../api/management.md#tags) calls them tags and marks the ones a directory grants as `directory`.
- OpenCode Go is a Console subscription name, not the Go programming language (go-echo).

## Related

- [SSO](./sso.md)
- [Members](./members.md)
- [Budgets](./budgets.md)
