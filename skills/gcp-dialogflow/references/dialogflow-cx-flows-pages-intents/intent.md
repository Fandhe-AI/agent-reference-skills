---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/intent
---

# Dialogflow CX intents

An intent categorizes an end-user's intention for one conversation turn. Intent matching compares end-user input (text, speech, or key-presses) with intent training phrases and can only occur for intents associated with an intent route in scope.

## Signature / Usage

### Default welcome intent

Created with every agent. For some languages it has training phrases such as "Hi" or "Hello". In the API it has this intent ID:

```text
00000000-0000-0000-0000-000000000000
```

If your agent initiates the conversation, trigger it by passing the value `projects/<PROJECT_ID>/locations/<LOCATION_ID>/agents/<AGENT_ID>/intents/00000000-0000-0000-0000-000000000000` in the `QueryInput.intent.intent` field of `detectIntent` or `streamingDetectIntent`.

### Default negative intent

Created with every agent; add negative-example training phrases to it. In the API it has this intent ID:

```text
00000000-0000-0000-0000-000000000001
```

### Annotating training phrases

Annotate every part meant to be extracted as a parameter; otherwise Dialogflow won't extract the value. In the console most annotations are created automatically for parts matching an existing entity type. With the API, annotate manually using the `TrainingPhrase` type used by the `Intent` type. Example: in "What is the forecast tomorrow for Tokyo?", annotate "tomorrow" with a `date` parameter and "Tokyo" with a `location` parameter.

### Intent export CSV (columns: Intent Display Name, Language, Phrase)

Annotations are encoded as `(annotated part)[entity, parameter]` so they are restored on import:

Adapted (not in the official docs): the two annotated `Phrase` values are enclosed in CSV double quotes, because the comma inside `[@sys.color, color]` would otherwise split each row into four columns under the three-column header.

```text
Intent Display Name,Language,Phrase
Shirt Selection,en,"I want a (green)[@sys.color, color] shirt"
,,"I would like a (yellow)[@sys.color, color] shirt"
Store Hours,en,When are you open?
,,What are your hours?
```

### Training phrase import CSV (single column, no heading)

```text
"I want a pony"
"I need a pony"
"I must have a pony"
```

### API methods on `Intent` (v3 and v3beta1)

`create`, `delete`, `get`, `patch/update`. REST: [v3](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.intents), [v3beta1](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3beta1/projects.locations.agents.intents).

### Matching and limits

- Intent detection confidence (confidence score) range: 0.0 (completely uncertain) to 1.0 (completely certain)
- Match rule: The highest scoring intent is returned if its score is greater than or equal to the classification threshold; otherwise a no-match event is invoked.
- Recommended training phrases: At least 10-20, depending on complexity of the intent.
- AI-generated training phrases: Default 3 at a time; generating more than 15 at a time can lead to errors.
- Intent suggestions availability: Only in the `global` and `us-central1` regions; must be enabled in general agent settings.

### Merge behavior when importing intents (name conflicts)

- Replace existing intents: An imported intent overwrites any same-named intent; also overwrites existing entities.
- Rename and import as new intents: The imported intent is renamed by appending "_1" to the display name.
- Merge with existing intents: Training phrases are added to the existing intent without duplicates.
- Keep original intents: The existing intent is unchanged; the conflicting intent is ignored. Non-conflicting intents are imported.

### Import modes for training phrases

- Import as new training phrases: Phrases in the files are added to the existing list.
- Replace existing training phrases: Existing training phrases are deleted and the file's phrases added.

Imported phrases are auto-annotated by default; select **Skip auto annotation** to disable.

## Options / Props

### Intent data

| Term | Definition |
|---|---|
| Display name | Name displayed on the console for the intent. |
| Labels | Labels that help categorize intents. For example: head intent. |
| Training phrases | Example phrases for what end-users might type or say (end-user input). When end-user input resembles one of these phrases, Dialogflow CX matches the intent; built-in machine learning expands on your list with other, similar phrases. |
| Parameters | You define your training phrases to use parameters to extract values from specific parts of the end-user input. |
| DTMF patterns | See DTMF for telephony integrations. |

## Notes

- Corrected from the official docs: the source's rows are `Shirt Selection,en,I want a (green)[@sys.color, color] shirt` and `,,I would like a (yellow)[@sys.color, color] shirt`, without quotes, so each has four comma-separated fields under the three-column header `Intent Display Name,Language,Phrase`. The example above quotes the `Phrase` field, as the same intent page does for its training phrase import CSV (`"I want a pony"`). The quoting was not checked against a real Dialogflow CX export.
- The advanced NLU model is case-sensitive, while the standard NLU model is not; scores can differ slightly for input that differs only in capitalization.
- Prefer defining entities explicitly rather than relying on implicit custom entity values created by annotating text that is not a defined entity value; the annotated text then becomes an entity reference value (and a synonym for map entities).
- Default negative intent affects all intent matching. Avoid very large numbers of phrases (for example, 10,000 phrases negatively impacts normal intent matching) and review them regularly.
- Cancel intents: create one or more (customarily named with "cancel"), associate them with in-scope intent routes that transition to a page handling cancellation, and include generic and topic-specific phrases.
- Head intents identify the primary purpose; supplemental intents identify related follow-up questions. "head intent" is a system label useful for filtering analytics. A route group can batch-add supplemental intents to multiple pages.
- Replacing existing intents on import and deleting intents are destructive; try them in a disposable project first.
- Console-only features in the source: auto-generate / auto-translate training phrases, intent suggestions with adjustable Cluster Size (smaller values suggest more intents with fewer phrases each), split intents, compare and merge intents, export/import intents and training phrases.
- The source also shows a client library link table (see flow.md).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/intent (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [handler.md](./handler.md)
- [entity.md](./entity.md)
- [entity-system.md](./entity-system.md)
- [page.md](./page.md)
