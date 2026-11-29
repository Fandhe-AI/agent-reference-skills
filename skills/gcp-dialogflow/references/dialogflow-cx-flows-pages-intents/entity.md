---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity
---

# Dialogflow CX entity types

Entity types control how data from end-user input is extracted. Dialogflow CX provides predefined system entities (dates, times, colors, email addresses, and so on) and lets you create custom entities, for example a `vegetable` entity type for a grocery store agent.

## Signature / Usage

### Entity terminology

- Entity type: defines the type of information to extract. In the API it is the `EntityType` type ([REST v3](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.entityTypes), [REST v3beta1](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3beta1/projects.locations.agents.entityTypes)).
- Entity entry: one row of an entity type; a reference value plus synonyms. In the API it is the `Entity` type (`EntityType.Entity` or `EntityType_Entity` in some client library languages).
- Reference value and synonyms: entries with several equivalent words or phrases have one reference value and one or more synonyms.

The following export layout for custom entity types is shown on the custom entities page (Preview):

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity-custom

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

### Entity type fields

- Entity type: Type of information to extract from user input, for example *vegetable*.
- Description (optional): Purpose of the entity type. Used by the model to produce higher-quality results when auto-generating reference value synonyms.
- Entity entry: A reference value (first column) and one or more synonyms (second column).
- Auto-generate synonyms: Default 3 synonyms per entity entry, generated from the reference value and entity type description.

## Options / Props

### Example entries for the `vegetable` entity type

| Reference value | Synonyms |
|-----------------|----------|
| scallion | scallion, green onion |
| bell pepper | bell pepper, sweet pepper |
| carrot | carrot |
| potato | potato, tater, tuber |

## Notes

- The synonyms list must also include the original reference value in order to produce a match to that value.
- The source also shows a client library link table (see flow.md).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity-custom (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity-custom

## Related

- [entity-system.md](./entity-system.md)
- [entity-custom.md](./entity-custom.md)
- [intent.md](./intent.md)
