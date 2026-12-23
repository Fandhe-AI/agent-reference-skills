# Text Watermarking Settings

Admin API endpoints that read and update which models watermark their text output, as an organization default with optional project overrides. Available only to organizations enabled for text watermarking.

## Signature / Usage

Organization default (`POST /v1/organization/text_watermarking` replaces the selection):

```bash
curl https://api.openai.com/v1/organization/text_watermarking \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
    -d '{}'
```

Project settings (an empty object reads the current settings without changing them):

```bash
curl "https://api.openai.com/v1/organization/projects/${PROJECT_ID}/text_watermarking" \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
    -d '{}'
```

Adapted (not in the official docs): the project URL is quoted (the official example leaves `$PROJECT_ID` unquoted).

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `enabled_model_ids` | string[] | Replaces the selected model IDs; an empty list disables watermarking; at most 100 distinct IDs, duplicates ignored |
| `source` (project) | `organization_default` \| `project_override` | `organization_default` restores inheritance (without `enabled_model_ids`); `project_override` or a model list without `source` creates an override |

## Notes

- A bare model ID covers every `service_tier` except `ultrafast` (including `default`, `flex`, `fast`, `priority`; for `auto` the resolved tier decides). To cover both where supported, send `["gpt-6.2-sol", "gpt-6.2-sol (ultrafast)"]`; use the suffix only in watermarking settings, never in generation requests.
- Organizations without access get HTTP 403 `text_watermarking_unavailable`, even with a valid Admin API key.
- Project reads fail with HTTP 409 `text_watermarking_selection_incomplete` when the project cannot see all selected fine-tuned models; restore access to read the full list (the saved selection stays intact).
- A concurrent write can return HTTP 409 with a null error code: read the latest settings and retry.
- Source: https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/text_watermarking/methods/update and https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/projects/subresources/text_watermarking/methods/update (Markdown twins retrieved 2026-12-23).

## Related

- [Organization Settings](./organization-settings.md)
- [Projects](./projects.md)
