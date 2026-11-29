---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/handler
---

# Dialogflow CX state handlers

State handlers (routes and event handlers) control the conversation by creating responses for end-users and/or transitioning the current page. Each handler has requirements, an optional fulfillment, and an optional transition target (a flow start page or a page within the active flow).

## Signature / Usage

### Processing steps

1. Scope: a handler must be in scope to have any effect.
2. Evaluation: each handler in scope is evaluated in order.
3. Call: a handler in scope that passes evaluation is called; its fulfillment runs and its transition target is applied.

### Scope rules

- Routes applied to the active flow: in scope if the current page is the flow start page; otherwise only if they have an intent requirement.
- Routes applied to the current page are in scope.
- Event handlers applied to the active flow or to the current page are in scope.
- Event handlers applied to a form parameter the agent is currently attempting to fill are in scope.

### Condition example

A condition can be set with **Customize expression**. A 10% chance condition (as written in this page):

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/reference/condition

```text
$sys.func.RAND() < 0.1
```

### Custom events

Events are identified by name; avoid names starting with `sys.` or `webhook.`. Invoke an event with the `queryInput.event` field of the `detectIntent` method of the `Session` type ([REST v3](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.sessions)).

### Handler call stack

When a session transitions to `END_FLOW`, it returns to the calling page and the handler call stack is preserved: handlers already evaluated from the calling page are skipped and the remaining handlers are evaluated in order. Example: page P has H1, H2, H3; H1 does not transition; H2 transitions to flow F; a page in F transitions to `END_FLOW`; P becomes active with preserved state and evaluation continues with H3.

### Handler types

- Route: An intent requirement (intent route), a condition requirement (condition route), or both; if both are given both must be satisfied.
- Event handler: An event, identified by name, which must be invoked.

### Where handlers apply

- Flow-level routes: Added to the flow start page. Condition-only routes are in scope only on the start page; intent routes are in scope for all pages in the flow.
- Page-level routes: In scope when the page is active.
- Flow-level event handlers: Every flow automatically has `no-match` and `no-input` handlers, which cannot be deleted.
- Page-level event handlers: Specific to a page.
- Parameter-level event handlers (reprompt handlers): Applied to a form parameter; custom events are not allowed.
- Flow-level route groups: Route group resources created with a flow as parent; reusable within the flow.
- Agent-level route groups: Created with an agent as parent; reusable within the entire agent, but disallow routes that transition to a non-symbolic page as target.

### Evaluation order

- First, routes with an intent requirement: Page-level; page-level groups; flow-level; flow-level groups (each in the order supplied).
- Second, routes with only a condition requirement: Page-level; page-level groups; flow-level and flow-level groups only if the current page is the flow start page.
- Third, event handlers: Parameter-level (reprompt handlers); page-level; flow-level.

### Limits

- Maximum flow stack limit: 25
- Long utterance length: 256 characters

## Options / Props

### Built-in events

| Event name | Flow-level | Page-level | Parameter-level | Invoked when |
|---|---|---|---|---|
| `sys.no-match-default` (No-match default) | ✔ | ✔ | ✔ | Flow/page level: input matches no in-scope intent. Parameter level: input does not satisfy the form parameter. |
| `sys.no-match-[1-6]` (No-match 1 - 6) | ✔ | ✔ | ✔ | If you provide handlers for these numbered events, they are invoked instead of `sys.no-match-default`, in order: `sys.no-match-1`, `sys.no-match-2`, ... |
| `sys.no-input-default` (No-input default) | ✔ | ✔ | ✔ | No end-user input received: empty text, empty audio or no recognized speech, or a no speech timeout. |
| `sys.no-input-[1-6]` (No-input 1 - 6) | ✔ | ✔ | ✔ | Numbered handlers are invoked instead of `sys.no-input-default`, in order. |
| `sys.invalid-parameter` (Invalid Parameter) |   |   | ✔ | A webhook response sets `WebhookResponse.pageInfo.formInfo.parameterInfo.state` to `INVALID`. |
| `sys.long-utterance` (Long Utterance) | ✔ | ✔ | ✔ | Input exceeds the maximum allowed length (256 characters) matched by non-generative intents or parameters. If not provided, treated as `no-match`. For streaming audio, triggered only after the client closes the audio stream. |
| `webhook.error` (Webhook Error) | ✔ | ✔ |   | Webhook call returned an error. Invoked only if no fine-grained webhook event handler matches the error code and no transition target is set in the original route. |
| `webhook.error.timeout` (Webhook Timeout) | ✔ | ✔ |   | Webhook call timed out. |
| `webhook.error.bad-request` (Webhook Invalid) | ✔ | ✔ |   | Webhook returned 400 Bad Request. |
| `webhook.error.rejected` (Webhook Rejected) | ✔ | ✔ |   | Webhook returned 401 Unauthorized or 403 Forbidden. |
| `webhook.error.unavailable` (Webhook Unavailable) | ✔ | ✔ |   | Webhook returned 503 Service Unavailable. |
| `webhook.error.not-found` (Webhook Not Found) | ✔ | ✔ |   | Webhook URL was unreachable. |
| `flow-cancelled` | ✔ | ✔ |   | Triggered by `END_FLOW_WITH_CANCELLATION`. |
| `flow-failed` | ✔ | ✔ |   | Triggered by `END_FLOW_WITH_FAILURE`. |
| `flow-failed-human-escalation` | ✔ | ✔ |   | Triggered by `END_FLOW_WITH_HUMAN_ESCALATION`. |

The specific `webhook.error.*` events are invoked only if no transition target is set in the original route that called the fulfillment with the failing webhook.

### Symbolic transition targets

| Symbolic transition target | Description |
|---|---|
| `START_PAGE` | Transition to the like-named active flow's start page. |
| `END_FLOW` | End the active flow and return to the page that caused the transition to the current flow. |
| `END_FLOW_WITH_CANCELLATION` | As `END_FLOW`; the calling page can handle it with the `flow-cancelled` event. |
| `END_FLOW_WITH_FAILURE` | As `END_FLOW`; handled with the `flow-failed` event. |
| `END_FLOW_WITH_HUMAN_ESCALATION` | As `END_FLOW`; handled with the `flow-failed-human-escalation` event. |
| `END_SESSION` | Clear the current session and transition to the special page `END_SESSION`. The next user input restarts the session at the start page of the Default Start Flow. |
| `PREVIOUS_PAGE` | Transition to the previous page that caused a transition to the current page; its page state is restored. |
| `CURRENT_PAGE` | Re-transition to the current page, for example to repeat something. |

## Notes

- General evaluation rules: only in-scope handlers whose requirements are satisfied can be called; a called handler without a transition target lets evaluation continue (multiple fulfillments can add multiple messages to the response queue); a called handler with a transition target ends evaluation. An intent is consumed when matched (only the first route for it is called, except under intent propagation); a condition is not consumed (multiple routes can be called); an event is consumed (only the first event handler is called).
- Webhook error in a called handler with fulfillment: if the handler has a transition target the webhook silently fails; if an event handler is in scope for the event it handles the event and evaluation ends; otherwise the webhook silently fails.
- Intent propagation: a route in flow F1 with intent I1 as requirement and flow F2 as transition target, plus a route in F2 that also requires I1, causes I1 to be matched twice for one input and both routes to be called.
- For `sys.no-match-<N>` and `sys.no-input-<N>`: while filling a form parameter only that parameter's reprompt handlers are checked (if none match, the initial prompt is repeated). Otherwise handlers across page and flow levels are checked; a flow-level `sys.no-input-1` with a page that defines only `sys.no-input-default` still triggers the flow-level handler on the first no-input. Define the numbered handler on the page to override it.
- Exceeding the flow stack limit may cause flows to be popped from the stack and lead to unexpected behavior with `END_FLOW`. If the flow stack is empty, `END_FLOW` ends the session.
- Source inconsistency: this page writes the random function as `$sys.func.rand()` in prose; the condition reference page writes `$sys.func.RAND()`.
- Conditions in the console: Match AT LEAST ONE rule (OR), Match EVERY rule (AND), or Customize expression.
- The source also shows Console steps for creating, reordering and deleting routes and event handlers.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/handler (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/reference/condition

## Related

- [condition.md](./condition.md)
- [flow.md](./flow.md)
- [page.md](./page.md)
- [intent.md](./intent.md)
- [session.md](./session.md)
