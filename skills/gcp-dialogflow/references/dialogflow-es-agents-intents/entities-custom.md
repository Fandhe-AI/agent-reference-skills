---
source: https://docs.cloud.google.com/dialogflow/es/docs/entities-custom
---

# Dialogflow ES custom entities

Custom entities match data specific to your agent, such as a `vegetable` entity type that matches the vegetables available for purchase with a grocery store agent. Create map entities with reference values and synonyms, and copy, move or delete entities in batches.

## Signature / Usage

### Create an entity type (gcloud, alpha)

The `gcloud alpha dialogflow entity-types create` help example creates an entity type with a display name and entities:

```bash
gcloud alpha dialogflow entity-types create \
    --display-name="color" --entities=red,blue
```

### Create a map entity (console)

1. Click **Create entity** and enter a name for the entity.
2. **Define synonyms** is already checked.
3. Click the first row and provide a reference value in the left column, then provide synonyms in the next column.
4. Continue adding rows for other entity entries and click **Save**.

With the API, see the EntityTypes reference (https://docs.cloud.google.com/dialogflow/docs/reference/common-types#entitytypes); the API field names are similar to the console field names.

## Notes

- Batch operations: **Copy** copies selected entities to the target agent; **Move** moves them to the target agent; **Delete** permanently deletes the selected entities and cannot be undone.
- Additional options for copy and move: **Copy related entities** moves or copies entities used in composite entities; **Overwrite entities** overwrites entities with the same name.
- Limitation: custom entity type names are unique for each agent. Entity type names should start with a letter and can contain `A-Z`, `a-z`, `0-9`, `_` (underscore), `-` (dash). Entity reference and synonym values have no such limitation.
- Define entities before adding training phrases to intents; the console then annotates the phrases automatically. If you create entities after training phrases, you can annotate the phrases manually.
- Destructive: batch **Delete** is permanent and **Overwrite entities** replaces same-named entities. Try batch operations in a disposable project first.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/entity-types/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/dialogflow/es/docs/entities-custom (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [entities-overview.md](./entities-overview.md)
- [entities-system.md](./entities-system.md)
- [entities-fuzzy.md](./entities-fuzzy.md)
- [intents-training-phrases.md](./intents-training-phrases.md)
