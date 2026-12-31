---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-functions
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-custom-functions
---

# Custom functions

`DefineFunction` declares a custom step's inputs and outputs; the `SlackFunction` default export implements it.

## Signature / Usage

Definition and handler live in one file under `functions/`:

```javascript
import { DefineFunction, Schema, SlackFunction } from "deno-slack-sdk/mod.ts";

export const GreetingFunctionDefinition = DefineFunction({
  callback_id: "greeting_function",
  title: "Generate a greeting",
  description: "Generate a greeting",
  source_file: "functions/greeting_function.ts",
  input_parameters: {
    properties: {
      recipient: {
        type: Schema.slack.types.user_id,
        description: "Greeting recipient",
      },
      message: {
        type: Schema.types.string,
        description: "Message to the recipient",
      },
    },
    required: ["message"],
  },
  output_parameters: {
    properties: {
      greeting: {
        type: Schema.types.string,
        description: "Greeting for the recipient",
      },
    },
    required: ["greeting"],
  },
});

export default SlackFunction(
  GreetingFunctionDefinition,
  ({ inputs }) => {
    const { recipient, message } = inputs;
    const salutations = ["Hello", "Hi", "Howdy", "Hola", "Salut"];
    const salutation =
      salutations[Math.floor(Math.random() * salutations.length)];
    const greeting =
      `${salutation}, <@${recipient}>! :wave: Someone sent the following greeting: \n\n>${message}`;
    return { outputs: { greeting } };
  },
);
```

Declare it in `manifest.ts`:

```javascript
export default Manifest({
  //...
  functions: [GreetingFunctionDefinition],
  //...
});
```

Unit-test with `SlackFunctionTester`:

```javascript
import GreetingFunction from "./greeting_function.ts";
import { SlackFunctionTester } from "deno-slack-sdk/mod.ts";
import { assertEquals } from "https://deno.land/std@0.153.0/testing/asserts.ts";

const { createContext } = SlackFunctionTester("greeting_function");

Deno.test("Greeting function test", async () => {
  const inputs = { message: "Welcome to the team!" };
  const { outputs } = await GreetingFunction(createContext({ inputs }));
  assertEquals(
    outputs?.greeting.includes("Welcome to the team!"),
    true,
  );
});
```

```
$ deno test functions/greeting_function_test.ts
```

## Options / Props

| Definition field | Required | Description |
| --- | --- | --- |
| `callback_id` | yes | Unique ID, max 100 characters |
| `title` | yes | Display name, max 255 characters |
| `source_file` | yes | Handler path relative to the project root |
| `description` | no | Short summary |
| `input_parameters` | no | `properties` plus `required` |
| `output_parameters` | no | `properties` plus `required` |

| Context property | Content |
| --- | --- |
| `env` | Environment variables (`.env` locally, `slack env set` deployed) |
| `inputs` | Declared input values |
| `client` | Slack API client |
| `token` | App access token |
| `event` | Full incoming event |
| `team_id` | Workspace ID |
| `enterprise_id` | Enterprise org ID, or empty string |

| Return property | Meaning |
| --- | --- |
| `outputs` | Must match `output_parameters`; required unless `error` is returned |
| `error` | Fails the function regardless of `outputs` |
| `completed` | Defaults to `true`; `false` keeps the execution open |

| Situation | Timeout |
| --- | --- |
| Deployed function | 60 seconds |
| Locally run function | 15 seconds |
| Deployed `block_suggestion`, `block_actions`, `view_submission`, `view_closed` | 10 seconds |

## Notes

- Changing a `callback_id` removes the old function and breaks workflows that reference it.
- Use `DefineProperty` so that `required` sub-properties of an object input are enforced. Object types are not supported in Workflow Builder.
- Custom functions can be used as steps in Workflow Builder.
- For graceful errors, wrap logic in try/catch and return `error` with an empty `outputs`.
- A timed-out third-party call can finish after Slack marks failure; locally this may surface as `token_revoked`. Interactivity handler timeouts appear in the client, not in logs.
- Deployed functions run without `--allow-env`; read variables from `env`.
- Mock HTTP calls in tests with `mock_fetch`; run all tests with `deno test`.
- External Slack Connect users cannot use workflows containing connector or workflow steps built by your organization (`home_team_only` warning).

## Related

- [Workflows](./workflows.md)
- [Custom function access](./custom-function-access.md)
- [Calling Slack API methods](./slack-api-calls.md)
- [Interactive messages and modals](./interactivity.md)
