---
source: https://docs.cloud.google.com/dialogflow/es/docs/entities-overview
---

# Dialogflow ES entities overview

Each intent parameter has a type, called the entity type, which dictates exactly how data from an end-user expression is extracted. Dialogflow provides predefined system entities for common data and supports custom entities for matching custom data.

## Signature / Usage

Entity entries with values and synonyms, as they appear in a webhook response that sets a session entity (example from the fulfillment webhook guide):

```json
{
  "fulfillmentMessages": [
    {
      "text": {
        "text": [
          "Choose apple or orange"
        ]
      }
    }
  ],
  "sessionEntityTypes":[
    {
      "name":"projects/project-id/agent/sessions/session-id/entityTypes/fruit",
      "entities":[
        {
          "value":"APPLE_KEY",
          "synonyms":[
            "apple",
            "green apple",
            "crabapple"
          ]
        },
        {
          "value":"ORANGE_KEY",
          "synonyms":[
            "orange"
          ]
        }
      ],
      "entityOverrideMode":"ENTITY_OVERRIDE_MODE_OVERRIDE"
    }
  ]
}
```

## Notes

- Entity type: defines the type of information to extract from user input (for example *vegetable*). Clicking **Create Entity** in the Dialogflow Console creates an entity type; in the API it is the `EntityType` type.
- Entity entry: each entity type has many entity entries; each entry provides a set of words or phrases considered equivalent, and each row of the console display is an entry. In the API it is the `Entity` type (`EntityType.Entity` or `EntityType_Entity` for some client library languages). Example entries for *vegetable*: "carrot"; "scallion, green onion"; "bell pepper, sweet pepper".
- Entity reference value and synonyms: for entries with multiple equivalent words or phrases (like the scallion example), you provide one reference value and one or more synonyms.
- System entities match many common types of data, such as dates, times, colors and email addresses. Custom entities match custom data (for example a *vegetable* entity that matches the vegetables available for purchase with a grocery store agent).
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/fulfillment-webhook
- Source: https://docs.cloud.google.com/dialogflow/es/docs/entities-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [entities-system.md](./entities-system.md)
- [entities-custom.md](./entities-custom.md)
- [entities-fuzzy.md](./entities-fuzzy.md)
- [intents-actions-parameters.md](./intents-actions-parameters.md)
