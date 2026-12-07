---
source: https://geminicli.com/docs/tools/ask-user
---

# Ask User tool (`ask_user`)

The `ask_user` tool lets Gemini CLI ask you one or more questions to gather preferences, clarify requirements, or make decisions. It supports multiple-choice, free-form text, and Yes/No confirmation.

## Signature / Usage

Multiple choice question:

```json
{
  "questions": [
    {
      "header": "Database",
      "question": "Which database would you like to use?",
      "type": "choice",
      "options": [
        {
          "label": "PostgreSQL",
          "description": "Powerful, open source object-relational database system."
        },
        {
          "label": "SQLite",
          "description": "C-library that implements a SQL database engine."
        }
      ]
    }
  ]
}
```

Text input question:

```json
{
  "questions": [
    {
      "header": "Project Name",
      "question": "What is the name of your new project?",
      "type": "text",
      "placeholder": "for example, my-awesome-app"
    }
  ]
}
```

Yes/No question:

```json
{
  "questions": [
    {
      "header": "Deploy",
      "question": "Do you want to deploy the application now?",
      "type": "yesno"
    }
  ]
}
```

## Options / Props

Tool name: `ask_user`. Display name: Ask User. File: `ask-user.ts`.

| Name | Type | Description |
| --- | --- | --- |
| `questions` | array of objects, required | A list of 1 to 4 questions to ask. |
| `questions[].question` | string, required | The complete question text. |
| `questions[].header` | string, required | A short label (max 16 chars) displayed as a chip/tag (for example, "Auth", "Database"). |
| `questions[].type` | string, optional | The type of question. Defaults to `'choice'`. `'choice'`: multiple-choice with options (supports multi-select). `'text'`: free-form text input. `'yesno'`: Yes/No confirmation. |
| `questions[].options` | array of objects, optional | Required for `'choice'` type. 2-4 selectable options. |
| `options[].label` | string, required | Display text (1-5 words). |
| `options[].description` | string, required | Brief explanation. |
| `questions[].multiSelect` | boolean, optional | For `'choice'` type, allows selecting multiple options. Automatically adds an "All the above" option if there are multiple standard options. |
| `questions[].placeholder` | string, optional | Hint text for input fields. |

## Notes

- Presents an interactive dialog to the user with the specified questions, pauses execution until the user provides answers or dismisses the dialog, and returns the user's answers to the model.
- Output (`llmContent`): a JSON string containing the user's answers, indexed by question position (for example, `{"answers":{"0": "Option A", "1": "Some text"}}`).
- Confirmation: Yes. The tool inherently involves user interaction.
- Distinct from the user-question tools of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/ask-user (v0.72.1, retrieved 2026-12-07)

## Related

- [tools-reference.md](./tools-reference.md)
- [planning-tools.md](./planning-tools.md)
