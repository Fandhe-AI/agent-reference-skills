<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-api-access / last verified: 2026-12-23 -->

# Set up the Compliance API

Enable the Compliance API for your organization, then create a Compliance Access Key (with scoped permissions) or an Admin API key. Required role: organization admin (Claude Console), or primary owner/organization owner (claude.ai), or parent organization owner (admin.claude.com).

## Signature / Usage

```bash
# After creating a Compliance Access Key in claude.ai
export ANTHROPIC_COMPLIANCE_ACCESS_KEY=sk-ant-api01-...

# After creating an Admin API key in Claude Console
export ANTHROPIC_ADMIN_KEY=sk-ant-admin01-...
```

## Options / Props

| Key type | Created in | Used for | Works with Compliance API? |
| --- | --- | --- | --- |
| Compliance Access Key (`sk-ant-api01-...`) | claude.ai > Organization settings > API | Activity Feed, chats, files, projects, sessions (in apps such as Cowork and Claude Code), users, org metadata, org settings | Yes (Safety Case endpoints accept only some; see Safety Cases API) |
| Console Admin API key (`sk-ant-admin01-...`) | Claude Console > Settings > Admin keys | Admin API and Compliance API Activity Feed | Activity Feed, plus Safety Cases for keys created while the Safety Cases API is available |
| Analytics API key | claude.ai > Organization settings > API | Claude Enterprise Analytics API | No |
| Claude API key (`sk-ant-api03-...`) | Claude Console > Settings > API keys | Calling Claude models through Claude API | No |

Compliance Access Key scopes (select when creating the key):

| Scope | Grants |
| --- | --- |
| `read:compliance_activities` | Read the Activity Feed |
| `read:compliance_user_data` | Read user chats, messages, files, projects, session metadata and transcripts, org users, user preferences, group members. Together with `read:compliance_org_data`, also reads who made a Security posture attestation (a user ID) |
| `delete:compliance_user_data` | Delete user chats, files, projects, and code artifacts |
| `read:compliance_org_data` | Read organization metadata and effective settings, and the current Security posture results (user/group listings need `read:compliance_user_data`). Through the Admin API, also reads the organization's connectors and members' connector requests (beta; these reads carry user IDs and some names and email addresses). With the Plugins API, also reads the organization's plugin and plugin marketplace inventory through the Admin API (including members' personal plugins and their files; the inventory identifies members) |

## Notes

- Source: https://platform.claude.com/docs/en/manage-claude/compliance-api-access (retrieved 2026-12-23)
- A new key covers one organization unless it is created at admin.claude.com (parent organization owner, Centralized Management), in which case it covers every organization under the parent.
- Safety Cases API: the Safety Case endpoints accept some Compliance Access Keys and Console Admin API keys (`read:org_audit` reads only the own organization's Safety Cases and Safety Notices, with a parent organization). Reading a flagged message uses an access token with the `flagged_messages:read` scope (Claude API), not a Console key; some Enterprise Admin API keys can also read them in some organizations (see Safety Cases API (https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-cases-api, retrieved 2026-12-23))
- Linked Console organizations with Enterprise Frontier Safeguards (EFS): accepting the EFS and Enterprise Data Controls terms turns on the Compliance API for that organization only (not the parent or siblings), it cannot be turned off there, and you should create a new Console Admin API key afterwards (older keys can fail). While the parent's Compliance API is off, only some endpoints work and only with a credential restricted to your organization.
- Enablement happens per organization type: claude.ai Enterprise (primary owner at claude.ai > Organization settings > API, or the parent organization owner at admin.claude.com), standalone Claude Console (Compliance API toggle on the Compliance page), Claude Platform on AWS (toggle or Update Compliance Settings with the `UpdateComplianceSettings` IAM action; Activity Feed needs `ListComplianceActivities`), and Claude Models on Google Cloud (Anthropic managed; `roles/claude.admin`). The last two create no keys and read the Activity Feed over HTTP with platform credentials.
- A leaked key: delete it, then query `activity_types[]=compliance_api_accessed` and keep activities whose `actor.type` is `api_actor` with the matching `actor.api_key_id`. Some calls (including successful ones) leave no activity, so absence does not prove the key was unused.
- Claude Enterprise parent organizations do not appear in Claude Console; create Compliance Access Keys in claude.ai Organization settings, not Claude Console.
- Compliance Access Key scopes are immutable after creation. To change scopes, create a new key and delete the old one.
- Turning the Compliance API off: activity that is not captured while off cannot be recovered. New activity is not recorded (earlier events stay), Access Transparency events are recorded but cannot be read until it is on again, local session transcripts are not captured, and keys cannot use `read:compliance_org_data` through the Admin API for plugins and connectors.
- Admin API keys carry `read:compliance_activities` only if the Compliance API was enabled for the organization at the time the key was created.
- Deleting a key takes effect on the next request; there is no grace period. Pagination cursors remain valid across key rotation (cursors are scoped to the organization, not the key).
- Use the smallest scope set needed; use two keys with separate scopes when a workflow both reads and deletes.

## Related

- [compliance-api.md](./compliance-api.md)
- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [compliance-content-data.md](./compliance-content-data.md)
- [compliance-errors.md](./compliance-errors.md)
