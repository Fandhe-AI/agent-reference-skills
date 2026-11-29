---
source: https://docs.cloud.google.com/dialogflow/es/docs/intents-training-phrases
---

# Dialogflow ES training phrases

Training phrases are example end-user expressions for each intent. When an end-user expression resembles one of them, Dialogflow matches the intent; built-in machine learning expands the list with similar phrases. Annotated parts of a phrase control which parameters are extracted at runtime.

## Signature / Usage

Annotate parts of a training phrase and configure the associated parameters. Example: in "What is the forecast tomorrow for Tokyo?", annotate "tomorrow" with a `date` parameter and "Tokyo" with a `location` parameter; for "What is the forecast on Friday for Sydney?" Dialogflow extracts `date` from "Friday" and `location` from "Sydney". A parameter value extracted by the associated entity is referenced with this format (from the actions and parameters guide):

```text
$parameter-name
```

Add phrases in the console by clicking the text field that shows "Add user expression", typing each phrase and pressing `Enter` after each. With the API, annotate training phrases and configure parameters manually using the `TrainingPhrase` and `Parameter` types of the Intents reference (https://docs.cloud.google.com/dialogflow/docs/reference/common-types#intents); the `Part.alias` field associates training phrase annotations with particular parameters.

## Notes

- Example mode: training phrases are written in natural language and annotated for parameter extraction.
- Template mode: training phrases contain direct references to entity types.
- Caution (source): Template mode is deprecated. Always use example mode for new training phrases.
- Create at least 10-20 (depending on complexity of intent) training phrases so the agent recognizes a variety of expressions. Example for a favorite-color intent: "I like red", "My favorite color is yellow", "black", "Blue is my favorite". The training phrase "I want pizza" also trains the agent to recognize expressions such as "Get a pizza" or "Order pizza".
- In the console most annotations are created automatically for parts that match an existing entity type; they are highlighted and editable. Manual annotation: select the text, pick the entity type, a parameter is created in the parameter table, then click **Save** and wait for training to finish.
- Implicit entities: annotating text that is not a value of the selected entity type makes the text an entity reference value of an implicitly added entity entry (and, for a map entity, also a synonym). Define entities explicitly rather than relying on implicitly defined custom entity values.
- Best practices for training phrases and annotations: see agent design best practices (https://docs.cloud.google.com/dialogflow/es/docs/agents-design#machine_learning_and_training).
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters
- Source: https://docs.cloud.google.com/dialogflow/es/docs/intents-training-phrases (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [intents-overview.md](./intents-overview.md)
- [intents-actions-parameters.md](./intents-actions-parameters.md)
- [entities-overview.md](./entities-overview.md)
- [agents-design.md](./agents-design.md)
