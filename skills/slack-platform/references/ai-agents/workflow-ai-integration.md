---
source:
  - https://docs.slack.dev/ai/workflow-ai-integration
  - https://docs.slack.dev/ai/ai-integrations
---

# Integrating AI into workflows

Put AI logic in a custom function so users can add it as a step in Workflow Builder.

## Signature / Usage

Manifest definition:

```yaml
functions:
  code_assist:
    title: Code Assist
    description: Get an answer about a code related question
    input_parameters:
      message_id:
        type: string
        title: Message ID
        description: The message the question was asked in.
        is_required: true
      channel_id:
        type: slack#/types/channel_id
        title: Channel ID
        description: The channel the question was asked in
        is_required: true
    output_parameters:
      message:
        type: string
        title: Answer
        description: The response from the Code Assistant LLM
        is_required: true
```

Bolt for JavaScript handler (core path):

Adapted (not in the official docs): `fail()` is awaited.
```javascript
app.function("code_assist", async ({ client, inputs, logger, complete, fail }) => {
  try {
    const { channel_id, message_id } = inputs;
    const result = await client.conversations.history({
      channel: channel_id,
      oldest: message_id,
      limit: 1,
      inclusive: true,
    });

    const messages = [
      { role: "system", content: DEFAULT_SYSTEM_CONTENT },
      { role: "user", content: result.messages[0].text },
    ];

    const modelResponse = await hfClient.chatCompletion({
      model: "Qwen/Qwen2.5-Coder-32B-Instruct",
      messages,
      max_tokens: 2000,
    });

    await complete({
      outputs: {
        message: convertMarkdownToSlack(
          modelResponse.choices[0].message.content,
        ),
      },
    });
  } catch (error) {
    logger.error(error);
    await fail({ error: `Failed to complete the step: ${error}` });
  }
});
```

## Options / Props

| Step | Action |
| --- | --- |
| 1 | Create a Slack app or agent |
| 2 | Add a [custom function](https://docs.slack.dev/workflows/workflow-steps) with the AI logic (manifest definition plus handler) |
| 3 | Deploy or run the app so the step becomes available |
| 4 | Users add the step in Workflow Builder by searching for it |

## Notes

- The manifest tells Workflow Builder the function's inputs and outputs.
- `DEFAULT_SYSTEM_CONTENT`, `hfClient` and `convertMarkdownToSlack` come from the full [code assistant tutorial](https://docs.slack.dev/tools/bolt-js/tutorials/code-assistant). The same can be done with Bolt for Python.
- The source handler also catches `not_in_channel` from `conversations.history`, calls `conversations.join`, then retries.
- Corrected from the official docs: the handler calls `fail()` without `await`, although it is asynchronous like `complete()`.

## Related

- [AI on Slack overview](./agent-overview.md)
- [Bolt for JavaScript](https://docs.slack.dev/tools/bolt-js)
