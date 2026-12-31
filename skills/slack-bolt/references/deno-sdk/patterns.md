---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/hello-world-app
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/announcement-bot
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/mobile-request
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/request-time-off-app
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/definition-bot
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/welcome-bot
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/workflows-with-ai-integrations
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/github-issues-app
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/governing-slack-connect-invites
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/open-authorization
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/virtual-running-buddies-app
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/give-kudos-app
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/time-zone-scheduling
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/weather-workflow
  - https://docs.slack.dev/tools/deno-slack-sdk/tutorials/workflow-builder-custom-step
---

# Workflow app patterns

Reusable shapes taken from the Deno Slack SDK tutorials.

## Signature / Usage

### Form, custom function, message

A link trigger passes `interactivity` to a workflow, a form collects input, and later steps read the form outputs.

(excerpts: `GreetingWorkflow`, `inputForm`, `GreetingFunctionDefinition`, and `Schema` are defined or imported elsewhere)

```js
const greetingFunctionStep = GreetingWorkflow.addStep(
  GreetingFunctionDefinition,
  {
    recipient: inputForm.outputs.fields.recipient,
    message: inputForm.outputs.fields.message,
  },
);
```

```js
GreetingWorkflow.addStep(Schema.slack.functions.SendMessage, {
  channel_id: inputForm.outputs.fields.channel,
  message: greetingFunctionStep.outputs.greeting,
});
```

### Approval buttons

Post buttons, return `completed: false`, then finish the execution from the block actions handler. Shown here as the handler tail (excerpt; `client`, `body`, and `approval_message` are defined earlier in the handler):

Adapted (not in the official docs): the result of `completeSuccess` is checked.

```ts
    const completion = await client.functions.completeSuccess({
      function_execution_id: body.function_data.execution_id,
      outputs: { approval_message: approval_message },
    });
    if (!completion.ok) {
      console.error("functions.completeSuccess failed", completion.error);
    }
```

### Several modals in one function

Chain view submission handlers by `callback_id`, carry state in `private_metadata`, and handle closing.

(excerpt: the handler functions named here are defined elsewhere)

```javascript
  .addViewSubmissionHandler(
    ["first-page"],
    showDefinitionView,
  )
  .addViewSubmissionHandler(
    ["add-definition"],
    showDefinitionSubmissionView,
  )
  .addViewSubmissionHandler(
    ["definition-submission"],
    showConfirmationView,
  )
```

### Create a trigger from a function

Create the second workflow's trigger at runtime, after checking `client.workflows.triggers.list` for an existing one. The app needs the `triggers:write` scope in `botScopes`.

(excerpt: the body of a helper function; `client`, `channel`, and `SendWelcomeMessageWorkflow` are defined elsewhere)

```javascript
  const triggerResponse = await client.workflows.triggers.create<
    typeof SendWelcomeMessageWorkflow.definition
  >({
    type: "event",
    name: "User joined channel",
    description: "Send a message when a user joins the channel",
    workflow:
      `#/workflows/${SendWelcomeMessageWorkflow.definition.callback_id}`,
    event: {
      event_type: "slack#/events/user_joined_channel",
      channel_ids: [channel],
    },
    inputs: {
      channel: { value: channel },
      triggered_user: { value: "{{data.user_id}}" },
    },
  });

  if (!triggerResponse.ok) {
    return { ok: false, error: triggerResponse.error };
  }
  return { ok: true };
```

### Call a third-party API

Read the key from `env`, call with `fetch`, and return `outputs` or `error`. List the host in `outgoingDomains`.

(excerpt: `env` comes from the function handler; the `fetch` call and its status check are omitted)

```javascript
    const headers = {
      Accept: "application/vnd.github+json",
      Authorization: "Bearer " + env.GITHUB_TOKEN,
      "Content-Type": "application/json",
    };
```

### Use an external-auth token

Declare an input of type `Schema.slack.types.oauth2`, then exchange it for the token inside the function.

(excerpt: `client` and `inputs` come from the function handler, which declares `google_access_token_id`)

```javascript
    const auth = await client.apiCall("apps.auth.external.get", {
      external_token_id: inputs.google_access_token_id,
    });

    if (!auth.ok) {
      return { error: `Failed to collect Google auth token: ${auth.error}` };
    }
```

## Options / Props

| Need | Pattern | Tutorial |
| --- | --- | --- |
| Draft, preview, send to many channels | `completed: false` plus button and view handlers; datastore keeps draft state | announcement-bot |
| Manager approval | Buttons with distinct `action_id` values in one handler | mobile-request, request-time-off-app |
| Lookup and add entries in a modal | `datastore.query`, then `response_action: "update"` | definition-bot |
| Greet users who join a channel | Function creates a `user_joined_channel` trigger | welcome-bot |
| Reply to email or threads with AI | Message event trigger with `filter`; a second trigger per thread | workflows-with-ai-integrations |
| Govern Slack Connect invites | Event trigger on `shared_channel_invite_requested` | governing-slack-connect-invites |
| Weekly report | Scheduled trigger plus datastore `BETWEEN` query | virtual-running-buddies-app |
| Custom step in Workflow Builder | `functions: [...]` in the manifest, no coded workflow | workflow-builder-custom-step, weather-workflow, time-zone-scheduling |

## Notes

- Workflow apps require a paid plan; a Developer Program sandbox is available.
- Custom steps appear in Workflow Builder while `slack run` is active. The local and deployed apps are separate, so reconnect Workflow Builder steps after `slack deploy`.
- A bot must be in a channel to read its events.
- Exclude the bot's own user ID in message trigger filters to avoid an endless loop.
- External Slack Connect users cannot use a workflow containing connector functions built by your organization.
- Source inconsistency: the governing-slack-connect-invites handler passes `token` while destructuring `tokens`, and builds a modal `view_payload` that it never sends.
- Source inconsistency: the workflows-with-ai-integrations manifest imports `thread_listener.ts`, while the file it creates is `thread_listener_function.ts`; the thread loop compares a message object to the bot ID.
- Source inconsistency: the weather-workflow function reads `process.env` although its handler receives `env`.

## Related

- [Workflows](./workflows.md)
- [Functions](./functions.md)
- [Interactive messages and modals](./interactivity.md)
- [Triggers](./triggers.md)
- [External authentication](./external-authentication.md)
