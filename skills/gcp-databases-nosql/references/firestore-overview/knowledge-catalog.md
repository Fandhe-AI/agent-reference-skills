---
source: https://docs.cloud.google.com/firestore/native/docs/knowledge-catalog
---

# Knowledge Catalog insights

Search and manage Firestore metadata (Native mode, Datastore mode and MongoDB compatibility) in Knowledge Catalog. It is enabled by default on new and existing Firestore databases and retrieves metadata automatically; enable the Knowledge Catalog API (`dataplex.googleapis.com`) first.

## Signature / Usage

View all Firestore databases (use `system=Firestore` for all Firestore assets):

```text
system=Firestore AND type=Database
```

Query a specific asset type, where `QUERY_STRING` is `firestore-database` or `firestore-schema`:

```text
type="projects/dataplex-types/locations/global/entryTypes/QUERY_STRING"
```

The source's example query:

```text
type="projects/1234567890/locations/global/entryTypes/firestore-schema"
```

## Options / Props

### Retrieved metadata

| Resource | Type | Fields |
|---|---|---|
| Database | Control plane | Edition, modes, location (including multi-regions), project ID, database name, created time |
| Database schema | Data plane | Name, collection, field data types, schema |

### Required roles and permissions

| Purpose | Role or permission |
|---|---|
| View Firestore metadata in search results | Cloud Datastore Viewer (`roles/datastore.viewer`) on the project with the resources; includes `dataplex.projects.search` |
| Search for databases | `datastore.databases.getMetadata` |
| Search for database schemas | `datastore.schemas.get` |
| Search entries (at least one, on the project used for search) | `roles/dataplex.catalogViewer` (the source also lists `roles/dataplex.catalogEditor` and `roles/dataplex.catalogAdmin`) |

### Limitations

| Limit | Details |
|---|---|
| Results | Truncated after 10,000 collection groups have been ingested |
| Batch ingestion | Updates can take up to 48 hours to appear |
| Live ingestion | Updates can take up to 5 minutes; collection groups aren't updated |
| Schemas in live ingestion | Updated for Enterprise edition only, covering the first 100 top-level primitive fields in alphabetical order; the rest follows 24 to 48 hours later |

## Notes

- Database and collection group IDs appear only if they contain letters, numbers or the characters in `""'-._~%%!$&'()*+,;=@/'`, are not UUID-formatted or empty, don't start with `/` and don't contain `//`.
- In the console, filter by **Systems** > **Firestore** (type aliases: Database, Database schema, Other) or by the aspect types **Firestore Database** and **Firestore Schema**; natural language search is also supported. Attach custom aspects to add business metadata.
- No charge for storing Firestore technical metadata; standard Knowledge Catalog pricing applies to API calls and business metadata enrichment.
- Source: https://docs.cloud.google.com/firestore/native/docs/knowledge-catalog (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/datastore/docs/knowledge-catalog (retrieved 2026-12-24; same content for Datastore mode)
- Source: https://docs.cloud.google.com/firestore/mongodb-compatibility/docs/knowledge-catalog (retrieved 2026-12-24; same content for MongoDB compatibility)

## Related

- [overview.md](./overview.md)
- [editions-overview.md](./editions-overview.md)
