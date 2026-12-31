---
source: https://docs.slack.dev/reference/methods/team.profile.get
---

# team.profile.get

Returns the definitions of the profile fields used by a team.

## Signature / Usage

```http
GET https://slack.com/api/team.profile.get
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.profile.get` |
| JavaScript (Bolt) | `app.client.team.profile.get` |
| Python (Bolt) | `app.client.team_profile_get` |
| Java (Bolt) | `app.client().teamProfileGet` |

Example success response:

```json
{
  "ok": true,
  "profile": {
    "fields": [
      {
        "id": "111111ABC",
        "ordering": 0,
        "label": "Phone extension",
        "hint": "Enter the extension to reach your desk",
        "type": "text",
        "possible_values": null,
        "options": {
          "is_scim": true,
          "is_protected": true
        },
        "is_hidden": false,
        "section_id": "123ABC"
      },
      {
        "id": "222222ABC",
        "ordering": 1,
        "label": "Date of birth",
        "hint": "When you were born",
        "type": "date",
        "possible_values": null,
        "options": {
          "is_scim": true,
          "is_protected": true
        },
        "is_hidden": true,
        "section_id": "123ABC"
      },
      {
        "id": "333333ABC",
        "ordering": 2,
        "label": "House",
        "hint": "Put on the sorting hat",
        "type": "options_list",
        "possible_values": [
          "Gryffindor",
          "Hufflepuff",
          "Ravenclaw",
          "Slytherin"
        ],
        "options": {
          "is_scim": false,
          "is_protected": false
        },
        "is_hidden": false,
        "section_id": "456DEF"
      }
    ],
    "sections": [
      {
        "id": "123ABC",
        "team_id": "T123456",
        "section_type": "contact",
        "label": "Contact Information",
        "order": 1,
        "is_hidden": true
      },
      {
        "id": "456DEF",
        "team_id": "T123456",
        "section_type": "custom",
        "label": "About Me",
        "order": 2,
        "is_hidden": true
      }
    ]
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `users.profile:read` |
| User token scopes | `users.profile:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `visibility` | string | no | — | Filters fields by visibility: `all` (default, everything), `visible` (`is_hidden` missing or false) or `hidden` (`is_hidden` true). Values: `all`, `visible`, `hidden`. Example: `all`. |

## Notes

- The usage text says the `profile` item supports only the `fields` key (the field definitions), but the example response also has `sections`.
- `is_scim` (inside `options` in the example response) decides how to update a field: if true use a SCIM API call, if false use `users.profile.set` with the field's `id`.
- The page's key table mixes fields and sections: `id`, `is_protected`, `is_scim`, `field_name`, `hint`, `label`, `possible_values`, `options` (object holding `is_protected` and `is_scim`), `ordering`, `section_id`, `section_type`, `type`.
- `type` can be `date`, `link`, `long_text`, `options_list`, `tags`, `text` or `user`. Users can create only `custom` section types.
- The usage text says `team_id` matters only with org-level tokens, but the page lists no `team_id` argument.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
