---
source: https://docs.cloud.google.com/knowledge-catalog/docs/manage-entry-links
---

# Entry links

An entry link connects two catalog entries (or columns) according to its entry link type. Create, update, view, look up, list and delete links with the Dataplex API. Entry links are generally available (GA, release note of November 30, 2026). Types are in [entry-link-types.md](./entry-link-types.md).

## Signature / Usage

Adapted (not in the official docs): `gcurl` is defined as a shell function instead of an alias, so it also works in non-interactive scripts.

```bash
gcurl() { curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" "$@"; }
```

Create a directional link (in the entry group of the `SOURCE` entry):

```bash
gcurl -X POST "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID_SOURCE/entryLinks?entryLinkId=ENTRY_LINK_ID" \
-d '{
  "entryLinkType": "projects/LINK_TYPE_PROJECT_ID/locations/LINK_TYPE_LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID",
  "entryReferences": [
    {
      "name": "projects/PROJECT_ID_SOURCE/locations/LOCATION_ID_SOURCE/entryGroups/ENTRY_GROUP_ID_SOURCE/entries/ENTRY_ID_SOURCE",
      "path": "SOURCE_SCHEMA_PATH",
      "type": "SOURCE"
    },
    {
      "name": "projects/PROJECT_ID_TARGET/locations/LOCATION_ID_TARGET/entryGroups/ENTRY_GROUP_ID_TARGET/entries/ENTRY_ID_TARGET",
      "type": "TARGET"
    }
  ]
}'
```

Create a non-directional link (`type` is `UNSPECIFIED` on both references; either entry's group):

```bash
gcurl -X POST "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID_1/entryLinks?entryLinkId=ENTRY_LINK_ID" \
-d '{
  "entryLinkType": "projects/LINK_TYPE_PROJECT_ID/locations/LINK_TYPE_LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID",
  "entryReferences": [
    {
      "name": "projects/PROJECT_ID_1/locations/LOCATION_ID_1/entryGroups/ENTRY_GROUP_ID_1/entries/ENTRY_ID_1",
      "type": "UNSPECIFIED"
    },
    {
      "name": "projects/PROJECT_ID_2/locations/LOCATION_ID_2/entryGroups/ENTRY_GROUP_ID_2/entries/ENTRY_ID_2",
      "type": "UNSPECIFIED"
    }
  ]
}'
```

Create a `schema-join` link with its required aspect (aspect map key format `PROJECT_ID.LOCATION_ID.ASPECT_TYPE_ID`):

```bash
gcurl -X POST "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/@bigquery/entryLinks?entryLinkId=ENTRY_LINK_ID" \
-d '{
  "entryLinkType": "projects/dataplex-types/locations/global/entryLinkTypes/schema-join",
  "entryReferences": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/@bigquery/entries/bigquery.googleapis.com/projects/PROJECT_ID/datasets/DATASET_ID/tables/TABLE_1",
      "type": "UNSPECIFIED"
    },
    {
      "name": "projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/@bigquery/entries/bigquery.googleapis.com/projects/PROJECT_ID/datasets/DATASET_ID/tables/TABLE_2",
      "type": "UNSPECIFIED"
    }
  ],
  "aspects": {
    "dataplex-types.global.schema-join": {
      "aspectType": "projects/dataplex-types/locations/global/aspectTypes/schema-join",
      "data": {
        "joins": [
          {
            "source": {
              "name": "TABLE_1",
              "fields": ["JOIN_COLUMN_1"]
            },
            "target": {
              "name": "TABLE_2",
              "fields": ["JOIN_COLUMN_2"]
            },
            "type": "JOIN",
            "inferenceSource": "USER"
          }
        ],
        "userManaged": true
      }
    }
  }
}'
```

Update the aspect of a link (`entryLinkType` and `entryReferences` must be sent and match the existing link). The update replaces the whole aspect: for `schema-join`, a payload with one join removes all other joins, so retrieve the link first and send every existing join:

```bash
gcurl -X PATCH "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID/entryLinks/ENTRY_LINK_ID?aspectKeys=ASPECT_KEY" \
-d '{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID/entryLinks/ENTRY_LINK_ID",
  "entryLinkType": "projects/LINK_TYPE_PROJECT_ID/locations/LINK_TYPE_LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID",
  "entryReferences": [
    {
      "name": "projects/PROJECT_ID_1/locations/LOCATION_ID_1/entryGroups/ENTRY_GROUP_ID_1/entries/ENTRY_ID_1",
      "type": "REFERENCE_TYPE_1"
    },
    {
      "name": "projects/PROJECT_ID_2/locations/LOCATION_ID_2/entryGroups/ENTRY_GROUP_ID_2/entries/ENTRY_ID_2",
      "type": "REFERENCE_TYPE_2"
    }
  ],
  "aspects": {
    "ASPECT_KEY": {
      "aspectType": "projects/ASPECT_PROJECT_ID/locations/ASPECT_LOCATION_ID/aspectTypes/ASPECT_TYPE_ID",
      "data": {
        "FIELD_NAME": "FIELD_VALUE"
      }
    }
  }
}'
```

View, look up and list:

```bash
gcurl -X GET "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID/entryLinks/ENTRY_LINK_ID"
```

```bash
gcurl -X GET "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID:lookupEntryLinks?entry=projects/PROJECT_ID_ENTRY/locations/LOCATION_ID_ENTRY/entryGroups/ENTRY_GROUP_ID/entries/ENTRY_ID&entryMode=ENTRY_MODE&entryLinkTypes=projects/LINK_TYPE_PROJECT_ID/locations/LINK_TYPE_LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID&pageSize=10"
```

```bash
gcurl -X GET "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID/entryLinks?pageSize=100&filter=entry_link_type%3D%22projects/LINK_TYPE_PROJECT_NUMBER/locations/LINK_TYPE_LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID%22"
```

Delete (removes the relationship only; entries and the link type are unchanged):

```bash
gcurl -X DELETE "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryGroups/ENTRY_GROUP_ID/entryLinks/ENTRY_LINK_ID"
```

## Options / Props

### Required roles (on the target entry group or project)

"Target entry group" is the source's wording for the group you work in, not the group of the `TARGET` entry: the create, update and system-link permissions below apply to the link's parent entry group (for a directional link, the `SOURCE` entry's group).

| Task | Role |
|---|---|
| Create, update and delete entry links | Dataplex Entry and EntryLink Owner (`roles/dataplex.entryOwner`) |
| Create links targeting glossary terms (`synonym`, `definition`) | Dataplex Catalog Editor (`roles/dataplex.catalogEditor`) |
| Use a custom entry link type from another project | Dataplex Entry Link Type User (`roles/dataplex.entryLinkTypeUser`) |
| Look up, view and list | Dataplex Catalog Viewer (`roles/dataplex.catalogViewer`) |

### Key permissions

| Operation | Permissions |
|---|---|
| Create (custom type) | `dataplex.entryLinks.create` on the parent entry group, `dataplex.entryLinkTypes.use` on the type, `dataplex.entries.link` on the referenced entries or their entry groups |
| Create (system type) | `dataplex.entryLinks.create` and `dataplex.entryGroups.use*EntryLink` on the parent entry group; `dataplex.glossaryTerms.use` on a target term (`synonym`, `definition`); `dataplex.entries.link` on the source entry or its group (`schema-join`, `definition`) |
| Update | `dataplex.entryLinks.update`; `dataplex.entryLinkTypes.use` (custom) or `dataplex.entryGroups.use*EntryLink` (system); `dataplex.entryGroups.useSchemaJoinAspect` (`schema-join`); `dataplex.entryLinks.create` if `allowMissing=true` |
| Look up | `dataplex.entries.get` (or a source read permission such as `bigquery.tables.get` or `dataplex.glossaryTerms.get`) on the queried entry; source read permission on the opposite entry unless `disableAuthorizedRetrieval` is `true` |

### Placement and location rules

| Rule | Detail |
|---|---|
| Parent entry group | Directional: the `SOURCE` entry's group, otherwise HTTP 400 `ENTRY_LINK_NOT_ALLOWED_IN_ENTRY_GROUP_ERROR`. Non-directional: the group of either entry |
| Project | A directional link is in the source entry's project. A non-directional link is in the project of either entry's group |
| Location | A directional link is in the source entry's location. A link in a regional group can reference only entries in the same region or `global` |
| Link type location | `global` or the same region as the link |
| `entryReferences`, `entryLinkType` | Immutable after creation (`INVALID_ARGUMENT` on change) |

### Query parameters and limits

| Item | Value |
|---|---|
| `lookupEntryLinks` | `entry` (required); `entryMode` `ENTRY_MODE_UNSPECIFIED` (default), `SOURCE` or `TARGET`; `entryLinkTypes` up to 10; `pageSize` default and maximum 10 |
| `entryLinks.list` | `pageSize` default 10, maximum 1,000; `filter` on `entry_link_type` and `entry_references.name` (AIP-160, project numbers only; `655216118709` for system types) |
| Aspects | At most one aspect per link; system aspect types only, and only if declared in the type's `requiredAspects` |
| Paths | `path` is optional on a source column; control plane targets such as glossary terms don't support paths |
| Self-links | A link can't reference the same entry twice |
| `entryLinkId` | 1 to 63 characters: lowercase letters, numbers, hyphens; starts with a letter, ends with a letter or number |

## Notes

- The aspect replacement behavior is described in the source of [use-data-insights-structured-data.md](../context-enrichment-insights/use-data-insights-structured-data.md).
- To look up entry links, enable the Dataplex API on the caller's attribution project.
- Adapted from the official docs: the source defines `gcurl` as `alias gcurl='curl ...'`, which is not expanded in non-interactive scripts; here it is a shell function with the same two headers.
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/manage-entry-links (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/entries-relationship (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (November 30, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [entry-link-types.md](./entry-link-types.md)
- [about-aspects.md](./about-aspects.md)
