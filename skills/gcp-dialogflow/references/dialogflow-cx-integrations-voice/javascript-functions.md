---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/dialogflow-messenger/javascript-functions
---

# Dialogflow CX Messenger JavaScript Functions

Functions you can call on the Dialogflow CX Messenger elements to affect its behavior. Before calling any of them, make sure the `df-messenger` element is loaded by listening for the `df-messenger-loaded` event.

## Signature / Usage

### `renderCustomText`

Renders a text message as if it came from the agent or was user entered. Arguments: `string` text message; `boolean` true for a message from the agent, false from the end user. Returns `void`.

```javascript
const dfMessenger = document.querySelector('df-messenger');
dfMessenger.renderCustomText('Custom text', true);
```

### `renderCustomCard`

Renders a custom card as if it came from Dialogflow CX fulfillment. Argument `payload`: a list of custom payload responses as defined in the Messenger fulfillment page. Returns `void`.

```javascript
const dfMessenger = document.querySelector('df-messenger');
const payload = [
  {
    "type": "info",
    "title": "Info item title",
    "subtitle": "Info item subtitle",
    "image": {
      "rawUrl": "https://example.com/images/logo.png"
    },
    "anchor": {
      "href": "https://example.com",
      "target": "_blank"
    }
  }
];
dfMessenger.renderCustomCard(payload);
```

### `sendQuery`

Sends a query to the Dialogflow CX API and waits for the response; simulates end-user input. Argument: `string` text query. Returns `Promise<void>`.

```javascript
const dfMessenger = document.querySelector('df-messenger');
dfMessenger.sendQuery('Describe shipping costs.');
```

### `sendRequest`

Sends a request to the Dialogflow CX API and waits for the response. Arguments: `string` request type, either `query` or `event` (custom event); `any` payload for the request type, a string for both supported types. Returns `Promise<void>`.

```javascript
const dfMessenger = document.querySelector('df-messenger');
dfMessenger.sendRequest('query', 'Describe shipping costs.');
```

### `setQueryParameters`

Sets default values for the `queryParams` field of the `detectIntent` request. Other Messenger methods can replace the respective defaults. Argument: `object` JSON data (schema: `QueryParameters`). Returns `void`.

Adapted (not in the official docs): `timeZone` is moved out of `parameters` to the top level of the object, where `QueryParameters` defines it.

```javascript
const dfMessenger = document.querySelector('df-messenger');
const queryParameters = {
  timeZone: "America/New_York"
};
dfMessenger.setQueryParameters(queryParameters);
```

### `setContext`

Sends generative personalization information from the end user to Dialogflow CX; it persists for the remainder of the session. Argument: `object` JSON data. Returns `void`.

```javascript
const dfMessenger = document.querySelector('df-messenger');
const metadata = {
  "subscription plan": "Business Premium Plus",
  "devices owned": [
    {
      model: "Google Pixel 7",
    },
    {
      model: "Google Pixel Tablet",
    },
  ],
};
dfMessenger.setContext(metadata);
```

### `clearStorage`, `clearAuthentication`, `startNewSession`

`clearStorage` clears the persistent storage and the current state of the agent dialog; by default it preserves the user's authentication status. `clearAuthentication` (no arguments) clears the authentication of the agent dialog. `startNewSession` starts a new session inside the agent dialog; by default it clears the message history but preserves the authentication status. All three return `void`; the optional `args` are listed under Options / Props.

```javascript
const dfMessenger = document.querySelector('df-messenger');
dfMessenger.startNewSession({ retainHistory: true });
```

### `openChat`, `closeChat`, `openMinChat`, `closeMinChat`

Call these on the `df-messenger-chat-bubble` element. `openChat` opens the chat and `closeChat` closes it (no arguments, return `void`; each does nothing if the chat is already open / closed). `openMinChat` opens a minimized version of the chat window (does nothing if the chat is already minimized; optional `args` under Options / Props), and `closeMinChat` closes the minimized chat (does nothing if it is already closed).

```javascript
const dfMessengerChatBubble = document.querySelector('df-messenger-chat-bubble');
dfMessengerChatBubble.openMinChat({
  anchor: 'top-left'
});
```

## Options / Props

### `clearStorage` arguments

| Name | Type | Description |
|---|---|---|
| `args` | `object?` | Optional argument to configure the clear storage operation. |
| `args.clearAuthentication` | `boolean?` | Optional flag to clear the authentication status. If set to true the authentication status will be cleared, otherwise it will be kept. |

### `startNewSession` arguments

| Name | Type | Description |
|---|---|---|
| `args` | `object?` | Optional argument to configure the new session creation. |
| `args.retainHistory` | `boolean?` | Optional flag to retain history. If set to true the history will be kept, otherwise it will be erased. |
| `args.clearAuthentication` | `boolean?` | Optional flag to clear the authentication status. If set to true the authentication status will be cleared, otherwise it will be kept. |

### `openMinChat` arguments

| Name | Type | Description |
|---|---|---|
| `args` | `object?` | Optional argument to configure the minimized chat. |
| `args.anchor` | `string?` | Optional `anchor` to configure where the minimized chat is being opened. Same logic as the `anchor` attribute on the chat bubble element. Defaults to `left-top`. |
| `args.showActorImages` | `boolean?` | Optional flag to show actor images (if specified on the `df-messenger-chat-bubble` element). Defaults to false. |

## Notes

- `sendRequest` with `event` expects a custom event name; see the Dialogflow CX handler documentation.
- Corrected from the official docs: the source example nests the time zone in the session parameters (`parameters: {` / `timeZone: "America/New_York"` / `}`). The function takes a `QueryParameters` object (the source links the REST v3 `QueryParameters` schema, so the field names are the JSON camelCase ones). In the `dialogflow.v3.json` Discovery document, `GoogleCloudDialogflowCxV3QueryParameters` has `timeZone` (string) as its own property, and `parameters` is a free-form object (`additionalProperties` of type `any`). The proto comments describe `time_zone` as "The time zone of this conversational query from the time zone database, e.g., America/New_York, Europe/Paris. If not provided, the time zone specified in the agent is used." and `parameters` as "Additional parameters to be put into session parameters" (https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/dialogflow/cx/v3/session.proto, retrieved 2026-11-29). Inside `parameters`, `timeZone` would only create a session parameter of that name and the query would keep the agent's time zone.
- Source inconsistency: the `openMinChat` argument table says `args.anchor` defaults to `left-top`, while the source example passes `anchor: 'top-left'`; both are kept as written.
- The source also shows one-line examples for `clearStorage`, `clearAuthentication`, `openChat`, `closeChat` and `closeMinChat` (for example `dfMessenger.clearStorage();` on the `df-messenger` element and `dfMessengerBubble.openChat();` on the `df-messenger-chat-bubble` element); omitted here because they repeat the patterns above.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/dialogflow-messenger/javascript-functions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [dialogflow-messenger.md](./dialogflow-messenger.md)
