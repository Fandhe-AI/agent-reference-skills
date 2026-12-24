---
source: https://docs.cloud.google.com/knowledge-catalog/docs/about-change-history
---

# Metadata change history (Preview)

Metadata change history records changes to catalog resources as unchangeable `ChangeEvent` records under an entry group. You can list and filter them, inspect before-and-after state and revert unwanted updates. It is **Preview** (subject to the "Pre-GA Offerings Terms"; available "as is" and might have limited support).

## Signature / Usage

List change events (`-` as the entry group ID lists all entry groups in the location):

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID_OR_WILDCARD/changeEvents"
```

Filter with an AIP-160 expression, URL-encoded in `filter`:

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID_OR_WILDCARD/changeEvents?filter=FILTER"
```

Get one event; only `get` returns `oldState` and `newState`:

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID/changeEvents/CHANGE_EVENT_ID"
```

Revert an aspect update with gcloud. Put the previous values from `oldState` in `revert_aspects.json`:

```json
{
  "ASPECT_KEY": {
    "data": {
      "status": "DRAFT"
    }
  }
}
```

```bash
gcloud dataplex entries update-aspects ENTRY_ID \
    --project=PROJECT_ID \
    --location=LOCATION_ID \
    --entry-group=ENTRY_GROUP_ID \
    --aspects=revert_aspects.json
```

The same revert with REST. The request body (`request.json`):

```json
{
  "aspects": {
    "ASPECT_KEY": {
      "data": {
        "status": "DRAFT"
      }
    }
  }
}
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID/entries/ENTRY_ID?updateMask=aspects&aspectKeys=ASPECT_KEY"
```

In the console, open the **Change History** page (under **Manage metadata**), open an event and click **Revert this change**.

## Options / Props

### ChangeEvent attributes

| Attribute | Content | Returned by |
|---|---|---|
| `eventTime`, `actionType` (`CREATE`, `UPDATE`, `DELETE`), `resourceType` (`ENTRY`, `ENTRY_GROUP`, `ENTRY_LINK`), `resource`, `author` | Basic facts of the change | List, Get |
| `changeMask` | Modified field paths (`*` for create and delete) | List, Get |
| `aspectKeys` | Modified aspect keys, `PROJECT_NUMBER.LOCATION_ID.ASPECT_TYPE_ID` (`@PATH` for path-level aspects) | List, Get |
| `oldState`, `newState` | Partial payloads of the changed fields and aspects (no `oldState` for create, no `newState` for delete) | Get only |

### Filter fields

| Filter | Example |
|---|---|
| Time range (`>`, `>=`, `<`, `<=`) | `event_time >= "2026-06-16T00:00:00Z"` |
| Author (exact or `*`; `system`, `unknown`, `deleted-user`) | `author = "user@example.com"` |
| Resource (`=` with `*`, or `:` prefix) | `resource = "projects/my-project/locations/us-central1/entryGroups/my-entry-group/entries/my-entry"` |
| Type and action | `resource_type = ENTRY`, `action_type = DELETE` |
| Aspect key (REST only during Preview) | `aspect_keys : "123456789012.us-central1.custom-aspect"` |

Filters combine with `AND`, `OR`, `NOT` and `-`, but a user or service account author must be a single top-level `AND` condition. `list` returns up to 10 events per page (`pageSize` up to 100), newest first.

### Supported resources

Tracked: entries (custom and system, such as BigQuery tables and views), custom entry groups including context sets, and entry links. Aspect changes appear in the events of the entry or entry link that holds them. Not recorded during Preview: glossaries, categories, terms, data products, data domains, entry types, aspect types, and the `related`, `synonym`, `definition`, packages and lineage entry link types.

### Console revert support

| Resource | Revert create | Revert update | Revert delete |
|---|---|---|---|
| Custom entry | Supported (deletes) | Supported | Not supported in console |
| System entry | Not supported | Only user-editable aspects modified through the Dataplex API | Not supported |
| Custom entry group or context set | Supported (deletes) | Display name, description, labels | Not supported in console |
| System entry group | Not supported | Not supported | Not supported |
| Entry link | Supported (deletes) | Not supported | Supported (re-creates with the original ID) |

### Required roles

| Task | Role |
|---|---|
| List events only | `roles/dataplex.catalogViewer` (project or entry group) |
| List and inspect | `roles/dataplex.catalogEditor` or `roles/dataplex.catalogAdmin` (project), or `roles/dataplex.entryGroupOwner` (entry group) |

Permissions are `dataplex.changeEvents.list` and `dataplex.changeEvents.get`; Catalog Viewer has only `list`, and `roles/dataplex.admin` has neither.

Reverting also needs write permission on the target: entries `dataplex.entries.update` / `delete` / `create`; entry groups `dataplex.entryGroups.update` / `delete`; entry links `dataplex.entryLinks.delete` / `create` (re-creating also needs `dataplex.entries.link` or `dataplex.glossaryTerms.use`, and use permission on the link type); changes to custom or system entry types, entry link types or aspect types also need use permission on them. Context sets and context entries need `dataplex.entryGroups.updateContextSet` / `deleteContextSet` or `dataplex.entries.updateContext` / `deleteContext` / `createContext`, which the Catalog roles don't include (grant `roles/dataplex.contentEditor`; `roles/dataplex.contentAdmin` to also revert a context set create).

## Notes

- A console revert submits a normal create, update or delete request, so IAM applies and each revert records a new event. System-managed updates (such as synced schemas) can't be reverted. Fields changed later that don't overlap stay intact; overlapping fields show a nonblocking conflict warning. Reverting a delete doesn't re-create dependent resources such as entry links. Entry group deletions can't be reverted.
- A revert changes catalog metadata: inspect `oldState` first. An aspect added by the change is removed through REST with `deleteMissingAspects=true` (include its key in `aspectKeys` and omit it from `aspects`), or with `gcloud dataplex entries remove-aspects`.
- The console can't revert the deletion of a custom entry, but you can re-create the entry from `oldState` of its `DELETE` change event with the gcloud CLI or the REST API.
- Retention is fixed at 30 days with no additional charge during Preview. Deleting an entry or entry group keeps its events; deleting the project deletes them. Events are returned only in reverse chronological order.
- The Google Cloud CLI can't list, filter or inspect change events during Preview; use the console or REST.
- The REST reference pages of this skill (`references/rest/dataplex/`) and its IAM pages (`references/iam/`) don't list `changeEvents`.
- The `.md.txt` twins of both source pages returned 404; code was taken from the HTML pages.
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/about-change-history (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/view-revert-change-history (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (December 21, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [metadata-change-feeds-overview.md](./metadata-change-feeds-overview.md)
- [audit-logging.md](./audit-logging.md)
