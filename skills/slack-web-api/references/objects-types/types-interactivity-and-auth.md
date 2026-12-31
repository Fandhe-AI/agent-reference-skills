---
source:
  - https://docs.slack.dev/reference/types/interactivity-type
  - https://docs.slack.dev/reference/types/user_context-type
  - https://docs.slack.dev/reference/types/oauth2-type
---

# Interactivity, user context and OAuth2 types

Types that carry the initiating user or an external provider credential into functions and workflows.

## Signature / Usage

```json
// ...
"input_parameters": {
  "interactivity": {
  "type": "slack#/types/interactivity"
  }
}
// ...
```

```javascript
// ...
input_parameters: {
  properties: {
    person_reporting_bug: {
      type: Schema.slack.types.user_context,
      description: "Which user?",
    },
  },
},
// ...
```

```javascript
// ...
  githubAccessTokenId: {
    type: Schema.slack.types.oauth2,
    oauth2_provider_key: "github",
  },
// ...
```

## Options / Props

| Type string | SDK constant | Extra properties |
| --- | --- | --- |
| `slack#/types/interactivity` | `Schema.slack.types.interactivity` | `interactivity_pointer` (string), `interactor` (`user_context`) |
| `slack#/types/user_context` | `Schema.slack.types.user_context` | `id` (the user's `user_id`), `secret` |
| `slack#/types/credential/oauth2` | `Schema.slack.types.oauth2` | `oauth2_provider_key` (in the samples) |

All also take `type`, `title`, `description`, `hint`, `default`, `examples`; see [primitive types](./types-primitive.md).

## Notes

- `interactivity_pointer` confirms that a function's interactivity was user-initiated.
- `user_context.secret` is used by Slack internally to validate `id`; apps can ignore it.
- In Workflow Builder, `user_context` has no input field. A workflow started by a user action (e.g. link trigger) passes it from the trigger, or from a later step that changes it (e.g. a button message). Otherwise (e.g. scheduled trigger) a step must set it first, and a workflow that cannot determine it cannot be published.
- External OAuth2 setup: [External authentication](https://docs.slack.dev/tools/deno-slack-sdk/guides/integrating-with-services-requiring-external-authentication).

## Related

- [Interaction payloads](./interaction-payloads.md)
- [Slack ID types](./types-slack-ids.md)
