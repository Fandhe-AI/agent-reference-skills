<!-- source: https://platform.claude.com/docs/en/manage-claude/enterprise-admin-api-key-scopes / last verified: 2026-12-23 -->

# Enterprise Admin API key scopes

Scopes an Enterprise Admin API key can hold, what each allows, who can select it, and which organizations a key reaches.

## Signature / Usage

Snippet taken from https://platform.claude.com/docs/en/manage-claude/user-management (a call that needs `read:members`):

```bash
curl "https://api.anthropic.com/v1/organizations/users?limit=20" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

| API | Scope | Allows |
|------|------|------|
| User management | `read:members` | List/look up members and invites; read roles and permissions |
| User management | `write:members` | Change roles, remove members, sign members out everywhere (beta), create/withdraw invites |
| User management | `read:rbac_groups` / `write:rbac_groups` | Read groups and members / create, rename, delete groups, add/remove members |
| Claude Academy | `read:academy` | Read Claude Academy enrollments, including members' email addresses |
| Project tags (beta) | `read:project_tags` / `write:project_tags` | Read tags, values, project tags / add values, set or remove project tags (all projects, private included) |
| IP allowlist (beta) | `read:ip_allowlist` / `write:ip_allowlist` | Read the allowlist / read and replace it |
| Plugins API | `read:plugins` / `write:plugins` | Read plugins, download files / upload, serve versions, delete, change installation settings |
| Connectors API (beta) | `read:connectors` | Read connectors, custom-role permissions, connector requests, blocks |
| Connectors API (beta) | `write:connector_requests` | Approve/deny connector requests; set/remove blocks |
| Claude Tag API | `read:claude_tag` / `write:claude_tag` | Read Slack settings and Bundles / set up and remove channels, change settings, change Bundles' instructions, repositories, plugins, credentials, and domains, attach and detach Bundles |
| Claude Code Managed Settings API (beta) | `read:claude_code_managed_settings` / `write:claude_code_managed_settings` | Read / change org-wide or group scoping, group order, group settings, defaults (own organization only) |
| Spend Limits API | `read:spend_limits` / `write:spend_limits` | Read per-user limits and increase requests / set, clear, approve, deny |
| Analytics APIs | `read:analytics` | Claude Enterprise Analytics API reports and Usage and Cost Analytics API reports |
| Compliance API | `read:compliance_activities` | Read the Activity Feed |
| Compliance API | `read:compliance_user_data` | Chats, files, projects, artifacts, session transcripts, organization users, user preferences (beta), group members |
| Compliance API | `delete:compliance_user_data` | Delete chats, files, projects, project documents, code artifacts |
| Compliance API | `read:compliance_org_data` | Organization metadata, effective settings, security posture, every Plugins API and Connectors API `GET` |
| Across several APIs | `read:org_audit` | All read endpoints of user management and the Compliance API, Plugins `GET`, Connectors `GET` (beta), IP allowlist read (beta) |

## Notes

- Who can select: the primary owner any scope; an organization owner only Compliance API scopes, and only on a key for their own organization
- One key can hold scopes from several APIs. Write and delete scopes do not cover read endpoints, except `write:ip_allowlist`; select the read scope too
- To assign the `managed` role on a role change or invite (and to assign groups on an invite), select both `write:members` and `write:rbac_groups`
- With `read:org_audit`, or both `read:compliance_user_data` and `read:compliance_org_data`, a key also reads who made a security posture attestation. `read:org_audit` is read-only, meant for security audits, and does not cover the Spend Limits or analytics APIs; only the primary owner can create it
- Source inconsistency: the row above says `read:org_audit` reads "every read endpoint of the Compliance API", while the Safety Cases API (https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-cases-api, retrieved 2026-12-10) limits it for the Safety Cases API: `read:org_audit` reads only the key's own organization's Safety Cases and Safety Notices, and only if that organization has a parent organization; flagged messages are readable in some organizations with `read:org_audit` or `read:compliance_user_data`. Full access (`read:compliance_review_cases`, `read:compliance_review_items`, `write:compliance_review_cases`) comes only from a Console Admin API key created while that API is available
- Most scopes act only on the organization the key was created in. Compliance API scopes on a new key reach all linked organizations only if created at admin.claude.com (Centralized Management). Group scopes act on groups owned by the parent organization and shared by linked organizations
- Scopes cannot be added to an existing key
- The `read:compliance_*` and `delete:compliance_user_data` scopes work only while the Compliance API is on
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-admin-api-key-scopes (retrieved 2026-12-23)

## Related

- [admin-api-keys](./admin-api-keys.md)
- [user-management](./user-management.md)
- [ip-allowlist](./ip-allowlist.md)
- [plugins-api](./plugins-api.md)
- [claude-tag-api](./claude-tag-api.md)
- [project-tags](./project-tags.md)
- [academy-enrollments](./academy-enrollments.md)
