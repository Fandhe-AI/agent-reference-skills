---
source: https://docs.cloud.google.com/knowledge-catalog/docs/manage-entry-link-types
---

# Entry link types

Entry link types and entry links connect related data and AI assets in Knowledge Catalog (formerly Dataplex Universal Catalog). An entry link type is the template that sets directionality, permitted entry types, mandatory aspects, authorization policies and permission bypass controls; an entry link is an instance that connects two entries (or entry sub-paths). Both are generally available (GA, release note of November 30, 2026). For creating links, see [entry-links.md](./entry-links.md).

## Signature / Usage

Adapted (not in the official docs): `gcurl` is defined as a shell function instead of an alias, so it also works in non-interactive scripts.

```bash
gcurl() { curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" "$@"; }
```

Create a directional (asymmetric) type.

Adapted (not in the official docs): the permission checks stay on. The source's example sets `disableAuthorizedRetrieval: true` on `source` and `disablePermissionCheck: true` on `target` (see Notes).

```bash
gcurl -X POST "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryLinkTypes?entryLinkTypeId=ENTRY_LINK_TYPE_ID" \
  -d '{
    "displayName": "DISPLAY_NAME",
    "description": "DESCRIPTION",
    "directed": {
      "source": {
        "allowedTypes": {
          "names": [
            "projects/PROJECT_ID/locations/LOCATION_ID/entryTypes/SOURCE_ENTRY_TYPE_ID"
          ]
        },
        "disableAuthorizedRetrieval": false
      },
      "target": {
        "allowedTypes": {
          "names": [
            "projects/PROJECT_ID/locations/LOCATION_ID/entryTypes/TARGET_ENTRY_TYPE_ID"
          ]
        },
        "disablePermissionCheck": false,
        "disableAuthorizedRetrieval": false
      }
    },
    "labels": {
      "environment": "production"
    }
  }'
```

Create a non-directional (symmetric) type:

```bash
gcurl -X POST "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryLinkTypes?entryLinkTypeId=ENTRY_LINK_TYPE_ID" \
  -d '{
    "displayName": "DISPLAY_NAME",
    "description": "DESCRIPTION",
    "undirected": {
      "entries": {
        "allowedTypes": {
          "names": [
            "projects/PROJECT_ID/locations/LOCATION_ID/entryTypes/ENTRY_TYPE_ID"
          ]
        },
        "disablePermissionCheck": false,
        "disableAuthorizedRetrieval": false
      }
    },
    "labels": {
      "team": "analytics"
    }
  }'
```

Create a type with required aspects:

```bash
gcurl -X POST "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryLinkTypes?entryLinkTypeId=ENTRY_LINK_TYPE_ID" \
  -d '{
    "displayName": "DISPLAY_NAME",
    "description": "DESCRIPTION",
    "directed": {
      "source": {
        "allowAllTypes": true
      },
      "target": {
        "allowAllTypes": true
      }
    },
    "requiredAspects": [
      {
        "type": "projects/dataplex-types/locations/global/aspectTypes/ASPECT_TYPE_ID"
      }
    ]
  }'
```

Get and list (for system types, use project `dataplex-types` and location `global`):

```bash
gcurl -X GET "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID"
```

```bash
gcurl -X GET "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryLinkTypes?pageSize=PAGE_SIZE"
```

Update a custom type:

```bash
gcurl -X PATCH "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID?updateMask=displayName,description,labels" \
  -d '{
    "displayName": "NEW_DISPLAY_NAME",
    "description": "NEW_DESCRIPTION",
    "labels": {
      "LABEL_KEY_1": "LABEL_VALUE_1",
      "LABEL_KEY_2": "LABEL_VALUE_2"
    }
  }'
```

Delete a custom type. Deleting it also deletes all existing entry links of that type:

```bash
gcurl -X DELETE "https://dataplex.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/entryLinkTypes/ENTRY_LINK_TYPE_ID"
```

## Options / Props

### Required roles (granted on the project)

| Task | Role |
|---|---|
| Create, update and delete custom entry link types | Dataplex Entry Link Type Owner (`roles/dataplex.entryLinkTypeOwner`) |
| Specify `requiredAspects` when creating a type | Dataplex Aspect Type User (`roles/dataplex.aspectTypeUser`) |
| View and list entry link types | Dataplex Catalog Viewer (`roles/dataplex.catalogViewer`) |

### System entry link types

Predefined, located in `global` (`projects/dataplex-types/locations/global/entryLinkTypes/ENTRY_LINK_TYPE_ID`), and can't be modified or deleted.

| Type | Direction | Meaning |
|---|---|---|
| `synonym` | Symmetric | Similar business glossary terms |
| `related` | Symmetric | Associated but not identical entries or terms |
| `definition` | Asymmetric | Data asset or column (`SOURCE`) to the glossary term that defines it (`TARGET`) |
| `schema-join` | Symmetric | Data assets that can be joined |

### Custom type configuration

| Property | Behavior |
|---|---|
| Directionality | `directed` or `undirected`; can't be changed after creation |
| Allowed entry types | Set `allowAllTypes: true` or list entry types in `allowedTypes.names`; updatable, and new types can be added incrementally |
| `requiredAspects` | System aspect types only (custom aspect types aren't supported); immutable after creation |
| `disablePermissionCheck: true` | Skips IAM `write` validation on that entry when a link is created, so users with read-only access to an upstream asset can create links |
| `disableAuthorizedRetrieval` | `false` (default): users need read permission on the opposite linked entry, otherwise entry names and paths are redacted to `*` and aspect data is cleared. `true`: source read permission checks are skipped during `lookup` |

Creating, updating or deleting an entry link type is a long-running operation. Updatable fields are `displayName`, `description`, `allowedTypes` and `labels`. Custom types live in the project and location where you create them.

## Notes

- `disablePermissionCheck` and `disableAuthorizedRetrieval: true` relax permission checks. The source suggests the former for upstream dependency links, where users link to datasets they don't own; the latter lets lookups return linked entries that the caller can't read at the source. Enable them only for that need.
- Adapted from the official docs: the source defines `gcurl` as `alias gcurl='curl ...'`, which is not expanded in non-interactive scripts; here it is a shell function with the same two headers.
- Delete is destructive (it removes the links of that type); try it on a test type first.
- Entry link types and entry links are subject to Dataplex API request and resource quotas (at most 100 entry link types per project per location); pricing follows standard metadata storage pricing with no separate charge for CRUD API calls.
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/manage-entry-link-types (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/quotas (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/entries-relationship (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (November 30, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [entry-links.md](./entry-links.md)
- [about-aspects.md](./about-aspects.md)
