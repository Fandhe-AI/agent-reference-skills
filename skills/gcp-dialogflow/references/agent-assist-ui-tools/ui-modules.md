---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules
---

# Agent Assist UI Modules

Agent Assist provides prebuilt, customizable UI component modules that you embed in any web application to show Agent Assist suggestions to agents. A conversation profile must be configured first. The UI module connector links the components, the agent desktop and the Agent Assist backend; all client communication is done by dispatching custom events.

## Signature / Usage

### Pick versions of the gstatic files

Retrieve the latest version of a gstatic file by specifying the latest version (`v1/companion_agent.js`) or a specific stable version of a gstatic file by specifying the exact version:

```html
<script src="https://www.gstatic.com/agent-assist-ui-modules/v1.1/companion_agent.js"></script>
```

Latest versions:

```text
      Container: v1.16 // Legacy
      Container: v2.7
      Common: v1.17
      Companion agent: v1.1
      Generative knowledge assist: v2.10
      Smart reply: v1.4
      Summarization: v1.3
      Transcript: v1.4
      Genesys Cloud: v1.1
```

### Configure a Content Security Policy

The following example shows the CSP directives that UI modules require in addition to your application and proxy origins:

```text
script-src 'self' 'wasm-unsafe-eval' https://www.gstatic.com;
style-src 'self' 'unsafe-inline' https://www.gstatic.com;
connect-src 'self' https://www.gstatic.com;
```

### Implement the UI module connector

Add the following code to your application to expose a global `UiModulesConnector` class that can then be instantiated and initialized:

```html
<script src="https://www.gstatic.com/agent-assist-ui-modules/v1/common.js"></script>
```

Methods (signatures as the source lists them, not a complete TypeScript declaration):

```text
constructor(): void;
init(config: ConnectorConfig): void;
disconnect(): void;
setAuthToken(token: string): void;
```

TypeScript interface for the connector configuration object:

```typescript
interface ConnectorConfig {
  /** Communication mode for the UI modules application. */
  channel: 'chat' | 'voice';

  /** Agent desktop to use. */
  agentDesktop: 'LivePerson' | 'GenesysCloud' | 'SalesForce' | 'GenesysEngageWwe' | 'Custom';

  /** Optional desktop source for metric tracking. */
  agentDesktopSource?: string;

  /** Conversation profile name to use. */
  conversationProfileName: string;

  /** API Connector config. */
  apiConfig: {
    /**
     * Authentication token to attach to outgoing requests. Should be a valid
     * OAuth token for Dialogflow API, or any other token for custom API
     * endpoints.
     */
    authToken: string;

    /**
     * Specifies a custom proxy server to call instead of calling the Dialogflow
     * API directly.
     */
    customApiEndpoint?: string;

    /** API key to use. */
    apiKey?: string;

    /**
     * Additional HTTP headers to include in the Dialogflow/proxy server API
     * request.
     */
    headers?: Array<readonly [string, string]>;
  }

  /** Event-based connector config. Required for voice/omnichannel conversations and some features of chat conversations. */
  eventBasedConfig?: {
    /** Transport protocol to use for updates. Defaults to 'websocket'. */
    transport?: string;

    /** Event-based library to use. */
    library?: 'SocketIo';

    /** Endpoint to which the connection will be established. */
    notifierServerEndpoint: string;

    /** Additional Socket.io connect options. */
    socketIoConnectOpts?: any;

    /** Options to retry initial Socket.io connection in case of failure. */
    backOffOpts?: {
      initialDelay: number;
      maxDelay: number;
      maxAttempts: number;
      connectionTimeout: number;
    };
  }

}
```

Example instantiation:

```javascript
const connector = new UiModulesConnector();

connector.init({
  channel: 'chat',
  agentDesktop: 'Custom',
  conversationProfileName: 'projects/my-project/locations/global/conversationProfiles/123',
  apiConfig: {
    authToken: 'abc123',
    customApiEndpoint: 'https://my-dialogflow-proxy-server.com',
  },
  eventBasedConfig: {
    notifierServerEndpoint: 'https://my-notifier-server-endpoint.com',
    transport: 'websocket',
    library: 'SocketIo',
  }
});
```

## Options / Props

### Choosing UI modules

| Features | Example UI modules |
|---|---|
| Companion agent, conversation summarization | Companion agent, Transcript |
| AI coach, (proactive) generative knowledge assist, smart reply, conversation summarization | Container V2, Smart reply, Transcript |

## Notes

- The Agent Assist features that can be implemented as UI module components are Companion agent, Knowledge assist, (Proactive) Generative knowledge assist, Smart reply, Conversation summarization and Transcript.
- Companion agent: a single component that embeds an interactive companion agent in the agent desktop. It supersedes most other Agent Assist features, but its UI module includes some complementary features such as conversation summarization, so you don't need the container alongside it.
- Feature container: a single component that renders the chosen non-companion-agent features in one unified, reactive panel; use it for AI coach, (proactive) generative knowledge assist, smart reply, or conversation summarization.
- Individual components: some features can be integrated individually, alongside the companion agent or the container. Voice desktops typically add the Transcript component. Other individual components are recommended only for custom applications that render modules in different sections of the page, or that need significant customization (for example a Smart reply module directly under the chat display). Import each feature-specific module and also import and initialize the UI module connector.
- Set `agentDesktop` to `Custom` if you created a custom UI module connector for an unsupported system.
- All UI modules can be used with any agent desktop platform, but Agent Assist only provides Open Source UI module integrations for Genesys Cloud, LivePerson, Twilio, and Salesforce. For any other agent desktop platform, you must create your own integration (custom events).
- Unless you're using version 1 of the container, you must implement the UI module connector to use UI modules.
- Specify an exact version for any production use. When upgrading versions, always upgrade all used scripts to the latest.
- If your host application enforces a Content Security Policy, allow UI module assets from `https://www.gstatic.com` and include `'wasm-unsafe-eval'` in the `script-src` directive. The companion agent and container UI modules use WebAssembly to render Markdown; if `script-src` blocks WebAssembly compilation, Markdown content can't render as formatted HTML. You don't need to allow `'unsafe-eval'`.
- `apiConfig.authToken` should be a valid OAuth token for the Dialogflow API (or any other token for custom API endpoints). The `abc123` token in the example is a placeholder; do not hard-code real tokens in page source.
- `headers?: Array<readonly [string, string]>;` is taken from the HTML source of https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules (retrieved 2026-11-29). The page writes the type argument unescaped inside the code block, so the browser treats `<readonly [string, string]>` as a tag and the rendered page and its Markdown twin show `headers?: Array;`.
- Price disclaimer: using UI modules incurs costs for the underlying services, including Pub/Sub, Memorystore for Redis and Cloud Run (see the respective pricing pages). Pub/Sub is covered by `gcp-messaging-workflows`.
- The source also covers the LivePerson tutorial and per-feature module pages (companion agent, knowledge assist, generative knowledge assist, smart reply, summarization, transcript) on separate pages.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-modules-container-v2.md](./ui-modules-container-v2.md)
- [ui-modules-events-documentation.md](./ui-modules-events-documentation.md)
