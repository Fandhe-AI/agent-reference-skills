---
source: https://geminicli.com/docs/cli/model
---

# Model selection (`/model`)

The `/model` command opens a dialog to configure the model used by Gemini CLI: Pro for complex tasks and reasoning, Flash for high speed, or Auto (recommended) to choose per task.

## Signature / Usage

Use the following command in Gemini CLI:

```
/model
```

Running this command will open a dialog with your options. You can also use the `--model` flag to specify a particular Gemini model on startup. Changes to these settings will be applied to all subsequent interactions with Gemini CLI.

## Options / Props

| Option | Description | Models |
| --- | --- | --- |
| Auto (Gemini 3) | Let the system choose the best Gemini 3 model for your task. | gemini-3-pro-preview, gemini-3-flash-preview |
| Auto (Gemini 2.5) | Let the system choose the best Gemini 2.5 model for your task. | gemini-2.5-pro, gemini-2.5-flash |
| Manual | Select a specific model. | Any available model. |

## Notes

- The `/model` command (and the `--model` flag) does not override the model used by sub-agents. Consequently, even when using the `/model` flag you may see other models used in your model usage reports.
- Best practices:
  - Default to Auto. For most users, the Auto option provides a balance between speed and performance, automatically selecting the correct model based on the complexity of the task (for example, web application development mixes complex architecture tasks and simple CSS generation).
  - Switch to Pro if you aren't getting the results you want. Pro provides the highest levels of reasoning and creativity (for example, a complex or multi-stage debugging task).
  - Switch to Flash or Flash-Lite if you need faster results (for example, converting a JSON object to a YAML string).
- The Gemini API itself and the Google GenAI SDK are covered by the google-gemini-api skill; this page covers only the Gemini CLI model selector.
- Source: https://geminicli.com/docs/cli/model (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)

## Related

- [Model routing](./model-routing.md)
- [Model steering](./model-steering.md)
