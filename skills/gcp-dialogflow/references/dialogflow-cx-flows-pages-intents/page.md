---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/page
---

# Dialogflow CX pages

A Dialogflow CX session can be described as a state machine whose states are pages. For each flow you define many pages; at any moment exactly one page is the current (active) page, and its flow is the active flow. When a flow initially becomes active, its start page becomes the current page. On each conversational turn the current page stays the same or transitions to another page.

## Signature / Usage

### Lifecycle of a page

Once a page becomes active, the agent performs these steps:

1. If entry fulfillment exists for the page, it is called. Static responses are added to the response queue. If partial response is enabled, Dialogflow CX flushes the response queue and sends all queued messages as a partial response to the streaming API caller. If the fulfillment has a webhook, it is called and may append more responses; these do not trigger an immediate flush.
2. If the page has form parameters, they may be pre-filled: a set session parameter with the same name as a form parameter is copied; if a route triggered the transition to this page and contains a matched intent, any intent parameter with the same name as a form parameter is copied.
3. State handlers in scope are evaluated according to the handler evaluation order rules (routes, event handlers, or reprompt handlers from the prior loop iteration). A called handler may run its fulfillment (static responses, partial response, webhook) and/or transition to its target flow or page, making the page inactive.
4. If the page has a form, required form parameters remain, and a reprompt handler was not followed in step 3, a form parameter prompt is added to the response queue (partial response and webhook are executed if enabled).
5. The remaining response queue messages are sent to the end-user and the agent waits for input.
6. If the input provides a prompted form parameter, the parameter is filled and processing continues at step 3.

### Reference to a page in the API

Use the `create`, `get`, `patch/update` and `delete` methods of the `Page` type ([REST v3](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.flows.pages), [REST v3beta1](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3beta1/projects.locations.agents.flows.pages)).

### Check that the page form is filled

A page form collects parameters (see the data list below). A condition route can check whether the current page's form is filled:

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/reference/condition

```text
$page.params.status = "FINAL"
```

### Data associated with pages

- Display name: a human-readable name for your page.
- Entry fulfillment (also known as Entry dialogue): the fulfillment to call when the page initially becomes active.
- Parameters: parameter values in a page form that capture structured input from the end-user.
- Routes: state handlers that may be called when the page is active.
- Route groups: the routes within these groups may be called when the page is active.
- Event handlers: event handlers that may be called when the page is active.

### Page settings

- Advanced speech settings: can optionally override the same flow speech settings and agent speech settings.
- Speech adaptation settings: page-level settings can optionally override the same flow speech adaptation settings.

## Notes

- A page does not appear on the console graph until transitions have been created with a target set to the page.
- The simulator execution steps viewer lets you switch between the steps of a conversation turn, and you can undo the last utterance to test different page transitions. The source walks through "I would like to rent a car" producing five steps: start page, route for intent `car_rental.reservation_create`, entering page `Pickup Location`, evaluating its entry fulfillment, and prompting for form parameter `pickup_location`.
- Deleting a page (`delete` method of the `Page` type) is destructive; try it in a disposable project first.
- The source also shows Console steps and a client library link table (see flow.md).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/page (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/reference/condition (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/reference/condition

## Related

- [flow.md](./flow.md)
- [handler.md](./handler.md)
- [session.md](./session.md)
- [condition.md](./condition.md)
