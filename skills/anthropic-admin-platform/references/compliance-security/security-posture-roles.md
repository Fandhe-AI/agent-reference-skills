<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-security-posture/roles / last verified: 2026-12-10 -->

# Roles for the Security posture page

What each role lets a member do on the Security posture page (claude.ai > Organization settings > Security posture; the page is headed Security Center), and who can read, replace, and delete attestation comments.

## Signature / Usage

Custom roles are set up at claude.ai > Organization settings > Roles. The access a member has on the page, by source (the first matching row applies):

| Access comes from | See | Attest | Clear | Turn off and on |
| --- | --- | --- | --- | --- |
| **Owner**, **Primary owner**, or a custom role with **Owner access** | Yes | Yes | Yes | Yes |
| **Can manage** (Security posture row) | Yes | Yes | Yes | No |
| **Can view** (Security posture row) | Yes | No | No | No |

```text
Admin permissions tab (custom role):
  Owner access            <- a row on the tab
  Security posture        <- row with settings: Can view / Can manage
```

## Notes

- Source: https://platform.claude.com/docs/en/manage-claude/compliance-security-posture/roles (retrieved 2026-12-10)
- A role gives access only if Security posture is available to the organization (see `security-posture.md`, availability). A custom role gives access only to a member whose role type on the Members page is **Custom** (not **User** or **Admin**), and the member must hold the role in the organization, not in its parent organization. Without a **Security posture** row, only Owner, Primary owner, and custom roles with **Owner access** have access. The row is not available on HIPAA-ready Enterprise plans.
- The Compliance API does not check any member's access to the page when it answers a call.
- Turning the page off makes the Security posture endpoint return 404 for the organization until it is turned on, even for a parent-organization key. While it is off, members who can see it get **Security Center is off**; those who can turn it off and on also get a **Turn on** button, while a member with access only from the **Security posture** row is told to ask an organization owner (a Primary owner or a custom role with **Owner access** can also turn it on).
- A member with **Can view** or **Can manage** sees every comment shown to an Owner, including comments saved by others, comments saved before the member got access, and the "reasons" on accepted risks for automatic or information-only controls. **Can manage** can also replace and delete comments, including others'. Clearing an attestation deletes its comment, whoever clears it, and cannot be undone. Role does not affect refused saves (see `security-posture-refused-saves.md`), which also apply to an Owner.

## Related

- [security-posture.md](./security-posture.md)
- [security-posture-refused-saves.md](./security-posture-refused-saves.md)
