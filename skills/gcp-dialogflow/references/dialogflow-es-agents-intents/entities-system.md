---
source: https://docs.cloud.google.com/dialogflow/es/docs/entities-system
---

# Dialogflow ES system entities

Dialogflow provides many system entities to extract common types from end-user expressions; for example `@sys.color` extracts values like "red" or "blue". Some system entities can be extended with additional values; the System entity reference lists which.

## Signature / Usage

To extend a system entity from the entities page, first use it in one of your parameters. The basic parameter reference format (from the actions and parameters guide):

```text
$parameter-name
```

Extend a system entity:

1. From the entities page: use the system entity in a parameter, open **Entities** > **System** tab (the system entities currently used by your agent are listed; grey font = not extendable, normal font = extendable), select an extendable entity and provide entity entries with the values to extend it with.
2. With the API: create system entity extensions similar to how you create custom entities, giving the name of the system entity and the values to extend it with.
3. While annotating a training phrase: if you manually annotate a training phrase part with an extendable system entity that does not include the selected value, you are prompted to add the value.

## Notes

- Full list of system entities, and which can be extended: System entity reference (https://docs.cloud.google.com/dialogflow/docs/reference/system-entities).
- System entity support differs for each language; see the system entity limitations (https://docs.cloud.google.com/dialogflow/es/docs/reference/system-entities#limits).
- Example from the source: add "blue-green" to the list of values for `@sys.color`.
- If you attempt to extend a system entity that is not extendable, you receive an error.
- API field names are similar to the console field names; see the EntityTypes reference (https://docs.cloud.google.com/dialogflow/docs/reference/common-types#entitytypes).
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters
- Source: https://docs.cloud.google.com/dialogflow/es/docs/entities-system (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [entities-overview.md](./entities-overview.md)
- [entities-custom.md](./entities-custom.md)
- [intents-training-phrases.md](./intents-training-phrases.md)
