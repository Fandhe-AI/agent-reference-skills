---
source: https://docs.slack.dev/reference/methods/canvases.sections.lookup
---

# canvases.sections.lookup

Finds the sections of a canvas that match given criteria.

## Signature / Usage

```http
POST https://slack.com/api/canvases.sections.lookup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api canvases.sections.lookup` |
| JavaScript (Bolt) | `app.client.canvases.sections.lookup` |
| Python (Bolt) | `app.client.canvases_sections_lookup` |
| Java (Bolt) | `app.client().canvasesSectionsLookup` |

Example success response:

```json
{
  "ok": true,
  "sections": [
    {
      "id": "temp:C:eBa219af721c664422cb90a52fac"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `canvases:read` |
| User token scopes | `canvases:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token that authenticates the request. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `canvas_id` | — | yes | — | Encoded canvas ID. Example: `F1234ABCD`. |
| `criteria` | — | yes | — | Criteria used to filter sections. Example: `{"section_types": ["any_header"], "contains_text": "CAN Report"}`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_deleted` | The canvas to be searched isn't available. |
| `canvas_disabled_user_team` | Canvas is turned off on the team the user belongs to. |
| `canvas_not_found` | The canvas being searched for isn't available. |
| `internal_error` | A Slack-side error occurred; retry. |

## Notes

- Returned section IDs can be used with `canvases.edit` to change a section or edit relative to it. Criteria can be combined to narrow results.
- Heading values for `section_types`: `h1`, `h2`, `h3`, or `any_header` for every level. Text blocks: `list`, `table`, `callout`, `blockquote`, `code_block`, and also `citation`.
- Embeds and other `section_types`: `user_unfurl` and `user_mention`; `file_unfurl`, `canvas_unfurl`, `message_unfurl`; `sfdc_record_unfurl` and `sfdc_record_mention`; plus `chart`, `flexbox`, `horizontal_line`.
- `contains_text` matches on section text, for example only `h1` or `h2` headings that include a given phrase.
- Some section types cannot be used as filters; a query without a section type may reveal them.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [canvases methods](./README.md)
- [Scopes](../../scopes/README.md)
