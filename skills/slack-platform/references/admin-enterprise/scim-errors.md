---
source: https://docs.slack.dev/reference/scim-api
---

# SCIM errors

Error codes returned by the SCIM API (in `detail` for SCIM 2.0).

## Signature / Usage

```json
{
    "schemas": [
        "urn:ietf:params:scim:api:messages:2.0:Error"
    ],
    "detail": "missing_schema_element",
    "status": 400
}
```

## Options / Props

| Error | Cause |
| --- | --- |
| `missing_authentication` | No token |
| `invalid_authentication` | Bad token, missing `admin` scope, non-admin installer or not Bearer |
| `permission_denied` | Token not allowed to do this |
| `plus_teams_only` | Plan lacks SCIM (Free, Pro) |
| `non_org_teams_only` | On Enterprise, install on the org |
| `unsupported_version` | SCIM version not supported |
| `bad_endpoint` | Unknown URL |
| `method_not_allowed` | Only `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| `too_many_requests` | Rate limit |
| `resource_locked` | Too many group updates too fast |
| `missing_schema_element` | No `schemas` |
| `invalid_request_payload` | Unsupported attributes in body |
| `invalid_attribute_format` | Wrong type for an attribute |
| `invalid_reserved_word` | Reserved word in an attribute |
| `invalid_emoji_not_allowed` | Emoji in a value |
| `improper_enterprise_schema_format` | `manager` lacks `managerId` |
| `addresses_invalid`, `emails_invalid`, `groups_invalid`, `roles_invalid`, `phoneNumbers_invalid`, `photos_invalid` | That attribute is invalid |
| `bad_email_address` | Nonexistent or malformed email |
| `email_empty` | Primary email missing |
| `email_invalid` | Bad email values |
| `email_taken` | Email exists |
| `missing_primary_email` | Removing primary without replacement |
| `username_empty` | Empty `userName` on `PUT` or `POST` |
| `username_invalid` | Invalid `userName` |
| `username_not_allowed` | Reserved name |
| `username_required` | Username parameter needed |
| `username_taken` | Must be unique, including against channel names |
| `username_too_long` | Over 21 characters |
| `long_nickname` | `nickName` over 21 characters |
| `truncation_error` | Could not truncate `userName` to avoid conflict |
| `invalid_display_name` | Name not allowed; send from IdP only at creation or disable user renaming |
| `invalid_name_maxlength` | Display name too long |
| `invalid_name_specials` | Characters such as `@` |
| `invalid_name_required` | Given and family name are only spaces |
| `invalid_starts_with_at` | `displayName` starts with `@` |
| `cannot_make_user_guest` | Admins and owners cannot become guests |
| `cannot_modify_owner` | Change workspace ownership in Slack admin |
| `cannot_modify_gdpr` | User was forgotten under GDPR |
| `cannot_disable_bot_user_with_scim` | Deactivate bots via bot admin |
| `cannot_disable_primary_owner` | Transfer primary ownership first |
| `primary_owner_check_failure` | Same, for a workspace in an org |
| `password_change_not_allowed` | `password` cannot be updated |
| `user_creation_failed` | User exists or creation failed |
| `unknown_user`, `no_such_user` | User does not exist |
| `cannot_decode_user_id` | Bad user ID |
| `missing_user_id` | No user ID |
| `unable_to_create_team_profile_fields` | Custom profile creation failed (limit 50 fields) |
| `no_such_group` | Group does not exist |
| `no_such_group_members` | Members do not exist |
| `missing_group_id` | No group ID |
| `group_creation_failed` | Create failed |
| `group_members_create_failed` | Group update failed |
| `group_member_max_exceeded` | Group full (see Notes) |
| `too_many_users` | Over 15,000 users in an update |
| `unable_to_add_deleted_or_guest_to_group` | Deleted or guest users |
| `idp_group_linked_to_channels` | Call `admin.conversations.restrictAccess.removeGroup` per link first |
| `failed_to_remove_users_for_linked_subteam` | Removing users from IdP group failed |
| `invalid_filter_group` | Malformed filter group |
| `incomplete_filter` | Malformed filter; use `filter=attribute eq "value"` |
| `invalid_query` | Bad entities or operators |
| `no_filters` | Empty filter |
| `query_building_failed` | Filter did not become a query |
| `database_query_failure` | Filter execution failed |
| `invalid_sort_order` | `sortOrder` not `ascending` or `descending` |

## Notes

- `group_member_max_exceeded` text is confusing: it calls 15k the recommended limit for IdP groups and 5k the maximum for user groups.

## Related

- [SCIM API](./scim-api.md)
