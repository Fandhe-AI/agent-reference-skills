---
source: https://docs.cloud.google.com/dialogflow/es/docs/quick/build-agent
---

# Create a Dialogflow ES agent (quickstart)

Console quickstart: create an agent, test the Default Fallback Intent, create intents with training phrases and responses, use system and custom entities as parameters, and chain intents with a follow-up intent and context parameter references.

## Signature / Usage

### Parameter references used in the quickstart

The quickstart uses `$language` in a text response, `$duration` for a parameter of the follow-up intent, and `#set-language-followup.language` (a parameter reference for an active context) to read a parameter from an active context. The reference formats, from the actions and parameters guide:

```text
$parameter-name
```

```text
#context-name.parameter-name
```

### Steps

1. Create the agent in the Dialogflow ES console: agent name, default language, default time zone, and an existing project (or **Create a new Google project**).
2. Two default intents exist: Default Welcome Intent (matches when the end-user begins a conversation) and Default Fallback Intent (matches when no other intent matches). Test the fallback by typing `What is your name?` in the simulator.
3. Create intent `get-agent-name` with training phrases `What is your name?`, `Do you have a name?`, `Tell me your name` and text response `My name is Dialogflow!`. Save and wait until the **Agent Training** dialog indicates that training is complete.
4. Create intent `set-language` with `I know English`, `I speak French`, `I know how to write in German`. Dialogflow detects a `language` parameter recognized as the `@sys.language` system entity. Add the text response `Wow! I didn't know you knew $language.`
5. Create custom entity `language-programming` (entries below) and add `I know javascript` and `I know how to code in Java` to `set-language`; add the second text response `$language-programming is an excellent programming language`.
6. Update the `set-language` response to `Wow! I didn't know you knew $language. How long have you known $language?`, then **Add follow-up intent** > **Custom**; Dialogflow names it `set-language - custom`. Add training phrases `3 years`, `about 4 days`, `for 5 years`.
7. Set the `set-language - custom` text response to `I can't believe you've known #set-language-followup.language for $duration!`

## Options / Props

### Custom entity `language-programming`

| Reference Value | Synonyms |
|---|---|
| JavaScript | JavaScript, js, ECMAScript |
| Java | Java |
| Python | Python, py |

## Notes

- Row created in the **Action & parameters** table for `set-language`: **Required** not checked (optional parameter); **Parameter Name** automatically `language`; **Entity** `@sys.language`; **Value** is the identifier used when referencing the value of this parameter; **Is List** not checked.
- In most cases, enter at least 10-20 (depending on complexity of intent) training phrases for reliable intent matching.
- The model checks the expression against every intent in the agent, assigns a score to each intent and matches the highest scoring intent. If the highest scoring intent has a very low score, the fallback intent is matched.
- Dialogflow can handle simple cases like plurality and capitalization; add all possible synonyms for your entries.
- The output context `set-language-followup` has lifespan 2 (active for two turns). Intents with an input context that matches an active context are prioritized when Dialogflow matches intents.
- If training phrases aren't automatically annotated, annotate them manually.
- Before running your agent in production, implement the production best practices at https://docs.cloud.google.com/dialogflow/es/docs/best-practices#prod.
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters
- The source also shows Console click-paths and screenshots, which are omitted. Next step in the source: the Fulfillment quickstart.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/quick/build-agent (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [basics.md](./basics.md)
- [intents-training-phrases.md](./intents-training-phrases.md)
- [intents-actions-parameters.md](./intents-actions-parameters.md)
- [entities-custom.md](./entities-custom.md)
- [contexts-input-output.md](./contexts-input-output.md)
