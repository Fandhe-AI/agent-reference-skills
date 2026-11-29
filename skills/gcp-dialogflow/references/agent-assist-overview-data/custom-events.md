---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/custom-events
---

# Agent Assist UI module custom events

All communication between an Agent Assist UI module and its connector happens through custom events. The UI module connector facilitates events between the agent desktop and the UI modules; for example, when a suggestion is received the connector dispatches an `analyze-content-received` event to the modules, which are subscribed to such events.

## Signature / Usage

### Dispatch a custom event

```javascript
dispatchAgentAssistEvent('event_name', {
  detail: event_payload,
});
```

Dispatching `analyze-content-received`:

```javascript
if (newMessageFromHumanAgent) {
  dispatchAgentAssistEvent('analyze-content-received', {
    detail: {
      participantRole: 'HUMAN_AGENT',
      request: {
        textInput: {text: newMessageFromHumanAgent},
        messageSendTime: new Date().toISOString()
      }
    }
  });
}
```

### Subscribe to a custom event

```javascript
addAgentAssistEventListener('event_name', function (event) {
  // `event.detail` contains the event payload.
});
```

Adapted (not in the official docs): `event.details` changed to `event.detail`, the property the source's own comment above names.

```javascript
addAgentAssistEventListener('smart-reply-selected', function (event) {
  var chipContent = event.detail;
  // Populate the agent chat box with the selected Smart Reply chip.
});
```

### Multiple UI module instances with `namespace`

Use this option if you notice messages and suggestions shared between distinct conversations in your agent desktop. The fragment keeps the source's `...` comments, so it is shown as `text`.

```text
const connector = new UiModulesConnector();
const config = {};
// ...other UI module connector config options
config.uiModuleEventOptions = { namespace: this.recordId }

const companionAgentElement = document.createElement("agent-assist-companion-agent");
// ...other UI modules HTML attributes
companionAgentElement.setAttribute("namespace", this.recordId);
```

## Notes

- Adapted from the official docs: the subscription example read `var chipContent = event.details;` while the source text says "`event.detail` contains the event payload."
- The source labels the JavaScript examples with a `json` code tag; they are JavaScript.
- The full list of UI module events and their payloads is in the UI module events API documentation: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules-events-documentation.
- A custom UI module connector must dispatch: an event to select the active conversation, which initializes the conversation along with its participants (`active-conversation-selected`); for chat conversations, an event whenever a new utterance is registered from the agent or customer (`analyze-content-requested`); a notification to the module system when 'dark mode' has been toggled in the primary application (`dark-mode-toggled`); an event to request that the conversation is marked as complete on the backend (`complete-conversation-requested`).
- A custom UI module connector must subscribe to: `smart-reply-selected` (for Smart Reply, update the agent's input field whenever a Smart Reply chip is selected) and `knowledge-assist-v2-answer-pasted` (for Generative Knowledge Assist, update the agent's input field whenever a knowledge assist answer is pasted into the input box).
- Multiple instances: to load multiple instances of the UI modules on the same page, agent desktops need multiple initialization instances; to keep them separate, pass a `namespace` configuration option at initialization to the UI modules and the `UIModulesConnector`.
- If you integrate UI modules into an agent desktop without a prebuilt UI module connector you must write a custom one; once created, return to the UI module implementation documentation (https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules) to configure the connectors and implement the modules. A custom connector works with any UI module client.
- The source also shows, in the connector, `this.api.analyzeContent(...).then(...)` dispatching `analyze-content-response-received` and a module listening for it; those fragments were left out.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/custom-events (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [backend-basics.md](./backend-basics.md)
- [feedback.md](./feedback.md)
