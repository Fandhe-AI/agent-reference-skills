---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity-system
---

# Dialogflow CX system entities

System entities extract common types from end-user expressions; for example `@sys.color` extracts values like "red" or "blue". Some system entities can be extended with additional values (for example adding "blue-green" to `@sys.color`).

## Signature / Usage

### Extend a system entity

1. Use the system entity in one of your parameters.
2. In the console, select the **Manage** tab, click **Entity Types**, then select the **System** tab. Entities in a grey font are not extendable; entities in a normal font are extendable.
3. Select an extendable entity and provide entity entries with the values to extend it with.

With the API, creating a system entity extension is similar to creating custom entities: provide the name of the system entity to extend and the values to extend it with. Extending a system entity that is not extendable returns an error.

The following annotation encoding from the intent export CSV shows a system entity (`@sys.color`) bound to a parameter:

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/intent

Adapted (not in the official docs): the two annotated `Phrase` values are enclosed in CSV double quotes, because the comma inside `[@sys.color, color]` would otherwise split each row into four columns under the three-column header.

```text
Intent Display Name,Language,Phrase
Shirt Selection,en,"I want a (green)[@sys.color, color] shirt"
,,"I would like a (yellow)[@sys.color, color] shirt"
Store Hours,en,When are you open?
,,What are your hours?
```

## Notes

- Corrected from the official docs: the source's rows are `Shirt Selection,en,I want a (green)[@sys.color, color] shirt` and `,,I would like a (yellow)[@sys.color, color] shirt`, without quotes, so each has four comma-separated fields under the three-column header `Intent Display Name,Language,Phrase`. The example above quotes the `Phrase` field, as the intent page does for its training phrase import CSV (`"I want a pony"`). The quoting was not checked against a real Dialogflow CX export.
- The full list of system entities, including which ones can be extended, is in the System entity reference (https://docs.cloud.google.com/dialogflow/cx/docs/reference/system-entities). System entity support differs for languages (https://docs.cloud.google.com/dialogflow/cx/docs/reference/language) and regions; see the system entity limitations.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/entity-system (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/intent

## Related

- [entity.md](./entity.md)
- [entity-custom.md](./entity-custom.md)
- [intent.md](./intent.md)
