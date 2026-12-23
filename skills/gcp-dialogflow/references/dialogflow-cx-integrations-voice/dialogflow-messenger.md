---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/dialogflow-messenger
---

# Dialogflow CX Messenger

The Dialogflow CX Messenger integration provides a customizable chat dialog for your agent that you can embed in your website. It supports authenticated (Google Identity) and unauthenticated end-user access, HTML / CSS customization, JavaScript events and functions, fulfillment response types, and answer feedback.

## Signature / Usage

### Embed

Paste the copied embed code in a webpage. The `<script>` and `<df-messenger>` elements go in the `<body>`. For an authenticated integration set the `oauth-client-id` attribute of `<df-messenger>` to your OAuth client ID. To use end-user identities for tool authentication, set the `access-token-name` attribute to any name, then use a Bearer Token with value `$session.params.ACCESS_TOKEN_NAME` for tool authentication. For responsive layouts add this to `<head>`:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

### Example with HTML customization, CSS customization and event handling

Adapted (not in the official docs): the `<!-- TODO ... -->` comments were removed from inside the `<df-messenger>` and `<df-messenger-chat>` start tags, because HTML comments are not valid inside a tag; the placeholder values are unchanged. The `df-url-suggested` handler parses the first suggested URL with `new URL()` and navigates only when the URL is `https:` and its origin is in `ALLOWED_ORIGINS` (replace `https://www.example.com` with the origins of your own sites).

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate" />
  <meta http-equiv="Pragma" content="no-cache" />
  <meta http-equiv="Expires" content="0" />
  <title>My chat</title>
  <style>
    df-messenger {
      /*
       * Customize as required. df-messenger will fill the
       * space that is provided.
      */
      position: absolute;
      right: 0;
      top: 0;
      bottom: 0;
      width: 320px;
      --df-messenger-primary-color: #0b57d0;
      --df-messenger-chat-background: #f3f6fc;
      --df-messenger-font-color: #1f1f1f;
    }
  </style>
  <script src="https://www.gstatic.com/dialogflow-console/fast/df-messenger/prod/v1/df-messenger.js"></script>
</head>
<body>
<df-messenger
    location="global"
    project-id="my-project-id"
    agent-id="my-agent-id"
    language-code="en"
>
  <df-messenger-chat
      chat-title="Agent Name"
  ></df-messenger-chat>
</df-messenger>

<script>
  const ALLOWED_ORIGINS = ['https://www.example.com'];
  // An example of handling events: Navigate to the first suggested URL.
  document.addEventListener('df-url-suggested', (event) => {
    if (Array.isArray(event.detail.suggestedUrls) &&
      event.detail.suggestedUrls.length) {
      let url;
      try {
        url = new URL(event.detail.suggestedUrls[0]);
      } catch (e) {
        return;
      }
      if (url.protocol === 'https:' && ALLOWED_ORIGINS.includes(url.origin)) {
        window.location.href = url.href;
      }
  }
});
</script>
</body>
</html>
```

### Custom feedback component

If answer feedback is enabled, the dialog adds thumbs up / thumbs down buttons by default. To supply a custom element, define a custom element on the website that emits `df-custom-submit-feedback-clicked`; its `detail` must be a string. The element name must be `df-external-custom-feedback`.

```javascript
class CustomFeedbackElement extends HTMLElement {
  constructor() {
    super();
    // It is not strictly required but recommended to contain the custom
    // element in a shadow root.
    this.renderRoot = this.attachShadow({mode: 'open'});
  }

  // Web component Lifecycle method.
  connectedCallback() {
    const wrapper = document.createElement('div');

    // Build the component as required.
    const button = document.createElement('button');
    button.innerText = 'Submit';
    button.addEventListener('click', () => {
      this._onSubmitClick();
    });
    wrapper.appendChild(button);

    this.renderRoot.appendChild(wrapper);
  }

  // Called when Submit button is clicked.
  _onSubmitClick() {
    const event = new CustomEvent("df-custom-submit-feedback-clicked", {
      // `detail` may be any string,
      // this will be sent to the backend to be stored.
      detail: JSON.stringify({
        "usefulness": 2,
        "accuracy": 3,
      }),
      // Required to propagate up the DOM tree
      // https://developer.mozilla.org/en-US/docs/Web/API/Event/bubbles
      bubbles: true,
      // Required to propagate across ShadowDOM
      // https://developer.mozilla.org/en-US/docs/Web/API/Event/composed
      composed: true,
   });
   this.dispatchEvent(event);
  }
}

(function() {
  // Registers the element. This name must be "df-external-custom-feedback".
  customElements.define('df-external-custom-feedback', CustomFeedbackElement);
})();
```

### Debugging locally

Embed the element in a page, start a local HTTP server for the page on a specific port, and open `http://localhost:port_number`.

## Notes

- Unauthenticated setup (**Unauthenticated API**): make sure billing is enabled on the project before enabling or testing the integration. Optional domain access restriction checks only the browser `Origin` header and doesn't authenticate callers.
- Authenticated setup (**Authenticated API with Google Identity**): create an OAuth consent screen for your organization with `https://www.googleapis.com/auth/cloud-platform` as a required scope; create an OAuth 2.0 Client ID and specify under **Authorized JavaScript origins** the HTTP origins allowed to host and query your agent (for example `https://your-company.com`); add each end user or a group as a principal with a least-privilege custom role that contains only the `dialogflow.sessions.detectIntent` and `dialogflow.sessions.streamingDetectIntent` permissions, plus the **Service Usage Consumer** (`roles/serviceusage.serviceUsageConsumer`) role (commands: [access-control.md](../dialogflow-cx-testing-security/access-control.md)). Use it instead of **Dialogflow API Client** (`roles/dialogflow.client`), which is intended for trusted clients and includes broader permissions to list and read conversation history; if you previously granted end users that role, also remove the binding, because IAM bindings are additive.
- `<df-messenger>` attributes in the example (`location`, `project-id`, `agent-id`, `language-code`) and the `chat-title` attribute of `<df-messenger-chat>` are marked in the source as values to update for your agent.
- Caution: enabling unauthenticated access lets anyone query your agent without signing in. Callers can send untrusted fields (such as `payload`, `endUserMetadata` and `queryInput.event`) and set or overwrite session parameters in the allowlist (or all session parameters if **Accept any parameter** is enabled or on pre-existing unconfigured integrations). Use it only when the agent serves public information, and don't rely on client-supplied fields or session parameters to verify identity or permissions; use authenticated access for non-public data or identity checks. Domain restriction is not authentication.

### Client parameter allowlist

- Unauthenticated integrations control which session parameters a browser can pass in `queryParams.parameters` with **Parameters from your website** in the integration dialog. By default no client-supplied session parameters are accepted.
- **Only accept the parameters listed below** (default): up to 100 session parameter names. In the console enter bare names (1-128 characters matching `^[A-Za-z0-9._-]+$`, omitting `$session.params.`). The Integration API and runtime matching ignore case and strip an optional leading `$session.params.` prefix. Unlisted parameters are dropped before reaching the agent.
- **Accept any parameter**: allows all client-supplied session parameters; use it only if the agent doesn't rely on session parameters for authorization or access control.
- Pre-existing unauthenticated integrations without a saved configuration keep accepting client-supplied session parameters until you save an allowlist.
- Built-in widget features that send session parameters need their names in the allowlist: file uploads send `files`, and access token forwarding sends the name configured in the `access-token-name` attribute.
- Unauthenticated callers can still send arbitrary `queryInput.event` names, `queryParams.payload` and `queryParams.endUserMetadata` values.
- Request filtering (release notes, December 14, 2026): unauthenticated requests must provide `queryInput` with text, event, audio or `toolCallResult` input (otherwise HTTP `400 Bad Request`) and are restricted to widget-supported fields in `queryInput`, `queryParams` (`timeZone`, `geoLocation`, `payload`, `parameters`, `channel`, `sessionTtl`, `endUserMetadata`) and `outputAudioConfig`. Dropped: top-level fields such as `session`; unsupported `queryParams` fields such as `currentPage`, `webhookHeaders`, `searchConfig` and `parameterScope`; all `queryParams.parameters` when a non-session `parameterScope` is provided; parameters targeting non-session scopes (`$flow.*`, `$request.*`); and session parameters omitted from the allowlist.

### Other behavior

- With authenticated access, the first time an end user uses the integration they are asked to select which scopes to allow, and must allow the Cloud API.
- If the integration was previously set up for the agent, click **Disable...** at the bottom of the configuration dialog before reconfiguring. After selecting the environment, access mode and style, click **Enable Conversational Messenger** (**Enable Dialogflow Messenger** in the legacy Dialogflow CX console) and copy the embeddable HTML code.
- Corrected from the official docs: the example's `<!-- TODO: update ... -->` comments inside the `<df-messenger>` / `<df-messenger-chat>` start tags were removed (for example `location="global" <!-- TODO: update agent location as needed -->`).
- Corrected from the official docs: the `df-url-suggested` handler assigned the suggested URL directly (`window.location.href = event.detail.suggestedUrls[0];`). The event fires when URLs of suggested resources are provided to the chat, so an unchecked value could send the embedding page to a `javascript:` URL or an untrusted site. The adapted handler ignores a value that `new URL()` cannot parse and navigates only to an allowlisted `https:` origin. `suggestedUrls` is a `string[]` (https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/dialogflow-messenger/javascript-events, retrieved 2026-11-28).
- Console click-paths (Manage > Integrations > Connect) are omitted. The source links HTML, CSS, JavaScript events and fulfillment pages for the customization options.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/dialogflow-messenger (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 14, 2026; retrieved 2026-12-24)

## Related

- [javascript-functions.md](./javascript-functions.md)
- [integration.md](./integration.md)
