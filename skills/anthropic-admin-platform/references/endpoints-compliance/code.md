<!-- source: https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/list, https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/retrieve_version, https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/download, https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/delete / last verified: 2026-12-10 -->

# Code Artifacts Compliance API

Compliance access to Claude Code Artifacts (persistent, potentially publicly-shared code/app artifacts distinct from chat Artifacts) owned by organizations under the parent organization.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/compliance/apps/code/artifacts` | List Code Artifacts, sorted by identifier (not creation time) |
| GET | `/v1/compliance/apps/code/artifacts/{artifact_id}/versions/{version_id}` | Stream one version's content as the response body |
| GET | `/v1/compliance/apps/code/artifacts/{artifact_id}/content` | Download: stream the Artifact's current content as the response body (latest version; for a Claude Doc, a ZIP of Word files, one per text tab; for a Claude Sheet, a ZIP holding one .xlsx file) |
| DELETE | `/v1/compliance/apps/code/artifacts/{artifact_id}` | Permanently delete a Code Artifact and all its versions |

```bash
curl https://api.anthropic.com/v1/compliance/apps/code/artifacts \
    -H "Authorization: Bearer $ANTHROPIC_COMPLIANCE_API_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `limit` | query, number | Max results (default 20, max 100) |
| `organization_ids[]` | query, array\<string\> | Filter by org ID/UUID (up to 500) |
| `user_ids[]` | query, array\<string\> | Filter by owner user ID (up to 200) |
| `updated_at.gt` / `gte` / `lt` / `lte` | query, string (RFC 3339) | Filter by update time; matches an **eventually-consistent index** — omit for compliance-complete enumeration, use overlap margin + dedupe by `id` for incremental export |
| `page` | query, string | Opaque pagination token from `next_page` |
| `artifact_id` | path, string | Tagged ID, e.g. `cart_abc123` |
| `version_id` | path, string | Opaque version identifier from the Artifact's `versions[]` list |
| `multi_file_format` | query, string (Download) | `zip` (its only value). Required to download a Claude Doc or a Claude Sheet; for other Artifacts, a latest version with more than one file comes back as a ZIP with an index `files.json` |
| `x-api-key` | header, string | API key |
| **Returns (list)** `data[].id` | string | Artifact ID |
| `data[].organization_uuid` | string | Owning organization |
| `data[].artifact_type` | enum | `code` (site published from Claude Code) or the built-in type: `claude_docs`, `claude_slides`, `claude_design`, `claude_design_systems`, `claude_motion`, `claude_dashboards`, `claude_sheets`; `other` = a built-in type not named yet |
| `data[].name` | string \| null | Current title; never falls back to a version identifier; holds the title even when `versions` is empty (Claude Doc / Sheet) |
| `data[].owner_user_id` | string \| null | Owner's user ID; null for Artifacts published by an agent session; when set, survives account deletion |
| `data[].published_version_id` | string \| null | Version a non-owner viewer would render; null for a Claude Doc or a Claude Sheet (see `versions`) |
| `data[].read_mode` | `"org"` \| `"owner"` \| `"public"` \| `"users"` | Who can view the artifact |
| `data[].versions[]` | array\<object\> | Up to ~20 most recent versions: `id`, `created_at`, `name` (metadata only) |
| `has_more` / `next_page` | boolean / string | Pagination |
| **Returns (delete)** `id` / `type` | string | `"code_artifact_deleted"` |

## Notes

- Path uses `/v1/compliance/apps/code/artifacts`; the docs URL slug is now `/api/compliance/apps/code/artifacts/...` (previously `/api/compliance/code/artifacts`).
- Download returns 404 for missing or unreadable Artifacts, 400 with `error.details.error_code` `cmek_key_disabled` when the organization's customer-managed key can't be used, and 503 when content can't be produced now (wait `Retry-After` seconds, or back off). For a Claude Doc, 422 `error_code` is `multi_file_unavailable` (no `multi_file_format=zip`), `document_unavailable` (no text to export), `document_too_large` (export over 16 MiB) or `cmek_org_unsupported`.
- Pages may be short or empty while `next_page` is still set — continue until `next_page` is absent.
- Version retrieval can 404 if the version was rotated out of retained history (re-list), or 503 while content upload is still in flight (retry with backoff).
- Delete is a destructive, irreversible operation; a 200 means deletion is initiated, content removal completes asynchronously. Repeated delete on an already-deleted artifact returns 404.

### Download details

- Claude Doc (`artifact_type: claude_docs`): `multi_file_format=zip` is required; the ZIP has no `files.json` and holds one Word file per text tab, in tab order, named `NN-<tab id>.docx` (`NN` from `01`; one tab gives `01-document.docx`).
- Claude Sheet (`claude_sheets`): `multi_file_format=zip` is required; the ZIP (no `files.json`) holds one `01-<id>.xlsx` with all tabs (plus one hidden tab listing dropdown options if any). Charts, conditional formatting and comments, among other things, are left out; a formula an .xlsx cannot hold is written as its result; if formulas cannot be calculated in time, every formula comes with `#VALUE!` in place of its result.
- Other Artifacts: the latest version; with `multi_file_format=zip` and more than one file, a ZIP with one top-level folder holding `files.json` (written last; treat an archive without it as incomplete) and `files/`. Content kept outside a version's files (data saved while people use the Artifact, separately uploaded files) is not included unless the index lists it. `files.json` fields: `artifact_id`, `version_id` (null on `/content`), `title`, `created_at`, `files[]` (`original_path`, `exported_as`, `sha256`, `size_bytes`, `mime_type`; use `exported_as` to find a file), `omitted_files[]` (`original_path`, `sha256`, `size_bytes`, `mime_type`; shared files of an Artifact type owned by another organization, or one with unrecognized access rules, can be left out while the response is still 200). At most 4,096 files, none over 32 MiB, 1 GiB total.
- Extra 422 `error_code`: `file_set_unavailable` (zip requested for a non-Doc / non-Sheet Artifact and a file path cannot be exported; do not retry); `document_unavailable` and `document_too_large` (over 16 MiB) apply to a Sheet's export as well as a Doc's.
- Version retrieval of a Claude Doc's or Sheet's version with more than one file returns 422 `multi_file_unavailable` with or without `multi_file_format=zip` (it holds only the web page that displays it); use `/content?multi_file_format=zip` instead.
- Headers: `Content-Type` (`application/zip` for a ZIP, otherwise the stored MIME type), `Content-Disposition` (`{artifact_id}.zip` / `.txt`; version download `{artifact_id}-{version_id}`), `Cache-Control: no-store, private`, `Content-MD5` when available (always on a Doc's or Sheet's ZIP; never on a version's ZIP). An error after the body has started stops it early with 200 already sent: treat a transfer that aborts before the last chunk as failed.
- List time filters match an eventually-consistent index, and Artifacts published before the field was recorded never match; folder changes (sharing, moving) can change `read_mode` without changing `updated_at`. For a point-in-time-complete export, re-enumerate after publishing quiesces (sorted by identifier, an Artifact published during an export may be omitted). Artifacts of a deleted child organization are not returned.
- Source: https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/list, https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/download and https://platform.claude.com/docs/en/api/compliance/apps/code/artifacts/retrieve_version (retrieved 2026-12-10)

## Related

- [apps-artifacts.md](./apps-artifacts.md) — chat Artifacts (distinct resource from Code Artifacts)
