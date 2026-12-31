---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/calling-slack-api-methods
---

# Calling Slack API methods

Custom functions call the Web API through the `client` context property of `SlackFunction`.

## Signature / Usage

(excerpt: `SlackFunction` and `ExampleFunctionDefinition` are imported elsewhere)

```js
export default SlackFunction(
  ExampleFunctionDefinition,
  ({ inputs, client }) => { // Add `client` here

  // ...
  },
);
```

Call a method inside the function (excerpt; `client`, `inputs`, and `blocks` are defined elsewhere):

Adapted (not in the official docs): a failed call returns an error instead of only logging it.

```js
    // Send the message to the manager
    const msgResponse = await client.chat.postMessage({
      channel: inputs.manager,
      blocks,
      // Fallback text to use when rich media can't be displayed (i.e. notifications) as well as for screen readers
      text: "A new time off request has been submitted",
    });

    if (!msgResponse.ok) {
      return { error: `Error during request chat.postMessage: ${msgResponse.error}` };
    }
```

## Options / Props

| Form | Example |
| --- | --- |
| `client.<noun>.<verb>` | `client.chat.postMessage` |
| `client.apiCall(method, args)` | `client.apiCall('chat.postMessage', {/* ... */});` |

## Notes

- Calls return promises; `await` them and check `ok`.
- `SlackFunction` manages the access token and validates inputs.
- Most methods need scopes listed in the manifest's `botScopes`.
- Any method that accepts a bot token can be called.
- Method details belong to the `slack-web-api` skill.

## Related

- [Custom functions](./functions.md)
- [Interactive messages and modals](./interactivity.md)
