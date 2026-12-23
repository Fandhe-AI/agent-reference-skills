---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity-custom
---

# Dialogflow CX custom entities

Custom entities match data specific to your agent, such as a `vegetable` entity type for a grocery store agent. Define entities before adding training phrases to intents; the console then annotates training phrases with existing entities automatically (otherwise annotate manually).

## Signature / Usage

### Create a custom entity (API)

Use the `create` method of the `EntityType` type ([REST v3](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.entityTypes), [REST v3beta1](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3beta1/projects.locations.agents.entityTypes)).

### Export / import JSON package layout (Preview)

The Json package export format is a zip file containing:

- `entityTypes`: directory of entity types.
  - `<entity type name>`: one directory per entity type display name.
    - `entities`: entity entry files, one `<language tag>.json` per language.
    - `<excludedPhrases>`: excluded phrase files, one `<language tag>.json` per language.
    - `<entity type name>.json`: entity-type-specific data not found in other files.

```text
folder entityTypes
 ⤷ folder Entity Type A
    ⤷ folder entities
       ⤷ insert_drive_file en.json
       ⤷ insert_drive_file en-gb.json
       ⤷ insert_drive_file en-ca.json
    ⤷ folder excludedPhrases
       ⤷ insert_drive_file en.json
       ⤷ insert_drive_file en-gb.json
       ⤷ insert_drive_file en-ca.json
    ⤷ insert_drive_file Entity Type A.json
 ⤷ folder Entity Type B
    ⤷ folder entities
       ⤷ insert_drive_file en.json
       ⤷ insert_drive_file en-gb.json
       ⤷ insert_drive_file en-ca.json
    ⤷ folder excludedPhrases
       ⤷ insert_drive_file en.json
       ⤷ insert_drive_file en-gb.json
       ⤷ insert_drive_file en-ca.json
    ⤷ insert_drive_file Entity Type B.json
```

### Limitations

- Custom entity type display name: Unique for each agent; should start with a letter and can contain `A-Z`, `a-z`, `0-9`, `_` (underscore), `-` (dash).
- Entity reference and synonym values: No such limitation.

### Merge behavior when importing entity types (name conflicts)

- Replace existing entity types: An imported entity type overwrites any same-named entity type.
- Merge with existing entity types: Entries are added without duplicates; synonyms under duplicate entries are merged.
- Rename and import as new entity types: The imported entity type is renamed by appending "_1" to the display name.
- Skip the entity types: The existing entity type is unchanged; the imported one is ignored.

### Feature stages

- Export and import custom entities: Preview (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support)
- Import entity entries: Preview

## Notes

- Import entity entries: imports into an existing entity type; the file format is the same as for importing entity types, but the file can contain only 1 entity type and all its entries are imported into the selected entity type. Duplicate entries are not duplicated and their synonyms are merged. Console action: **Import to entity**.
- Replacing existing entity types on import overwrites them; try it in a disposable project first.
- `EntityTypes.ImportEntityTypes` checks (release notes, December 14, 2026): canonical `parent` and `targetEntityType` resource names are validated, and `targetEntityType`, when set, must belong to the same project, location and agent as `parent`. Authorization evaluates against the parent agent: `dialogflow.entityTypes.update` on both `parent` and `targetEntityType` when it is set, and `dialogflow.entityTypes.update` in addition to `dialogflow.entityTypes.create` on `parent` when it is omitted with `mergeOption` `MERGE` or `REPLACE` (all predefined roles that grant `create` already include `update`).
- The source also shows Console steps for create, export and import, and a client library link table (see flow.md).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity-custom (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 14, 2026; retrieved 2026-12-24)

## Related

- [entity.md](./entity.md)
- [entity-system.md](./entity-system.md)
- [intent.md](./intent.md)
