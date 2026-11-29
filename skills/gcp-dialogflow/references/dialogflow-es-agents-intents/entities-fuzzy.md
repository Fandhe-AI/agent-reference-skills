---
source: https://docs.cloud.google.com/dialogflow/es/docs/entities-fuzzy
---

# Dialogflow ES fuzzy matching entities

By default, entity matching requires a match for one of the entity entries, their synonyms, or their morphological forms (stemming), which works well for single-word values but not for multi-word values and synonyms. With fuzzy matching enabled, the ordering of the words in a value or synonym does not matter.

## Signature / Usage

Create a fuzzy matching entity in the console: open an existing entity or create a new one, check **Fuzzy matching**, enter one or more entries, click **Save**. With the API, set the `enable_fuzzy_extraction` field to true for the `EntityType` when creating or updating entities.

Creating an entity type with gcloud (`gcloud alpha dialogflow entity-types create` help example; it does not set fuzzy matching):

```bash
gcloud alpha dialogflow entity-types create \
    --display-name="color" --entities=red,blue
```

Example: a *ball* entity should match "ball", "red ball", "ball red", "small ball", "ball small", "small red ball", "small ball red", "red small ball", "red ball small", "ball small red" and "ball red small". Normally each permutation needs an entry value or synonym; with fuzzy matching the entries "ball", "red ball", "small ball" and "small red ball" trigger a match for all of them.

## Notes

- Limitations: fuzzy matching cannot be enabled for regexp entities (the features are mutually exclusive); it should not be enabled for entities used to match strict values like IDs or national identification numbers.
- Partial matches: for multi-word synonyms Dialogflow attempts to match the closest synonym, which may include partial matches; for the synonym "cold brew coffee" and the input "cold coffee", the entity is matched unless there is a better match.
- Spell correction: input that could be a misspelling of an entity synonym may match; for the synonym "lumber" and the input "number", the entity may be matched.
- Console: **Entities** in the left sidebar menu. API field names are similar to the console field names; see the EntityTypes reference (https://docs.cloud.google.com/dialogflow/docs/reference/common-types#entitytypes).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/entity-types/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/dialogflow/es/docs/entities-fuzzy (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [entities-overview.md](./entities-overview.md)
- [entities-custom.md](./entities-custom.md)
