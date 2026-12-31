---
source: https://docs.slack.dev/ai/slackbot-mcp-client/returning-rich-responses
---

# MCP Apps in Slackbot

Tools can point to an HTML/JS UI resource that Slack renders as an interactive iframe in the conversation.

## Signature / Usage

Response shape that triggers rendering:

```json
{
  "content": [
    {
      "type": "text",
      "text": "You have 4 pending tasks"
    }
  ],
  "_meta": {
    "ui": {
      "resourceUri": "ui://acme/task-dashboard"
    }
  }
}
```

Registering the UI resource (`@modelcontextprotocol/ext-apps/server`):

```javascript
  registerAppResource(
    server,
    "Dice Roller",
    RESOURCE_URI,
    {
      mimeType: RESOURCE_MIME_TYPE,
      description: "Interactive dice roller UI",
    },
    async () => ({
      contents: [
        {
          uri: RESOURCE_URI,
          mimeType: RESOURCE_MIME_TYPE,
          text: DICE_HTML,
          _meta: {
            ui: {
              csp: {
                resourceDomains: ["https://esm.sh"],
                connectDomains: ["https://esm.sh"],
              },
            },
          },
        },
      ],
    }),
  );
```

In the page script:

```javascript
    app.ontoolresult = (params) => {
      console.log("[dice] ontoolresult", params);
      if (params.structuredContent) {
        render(params.structuredContent);
      }
    };
```

## Options / Props

| Integration type | Tool returns | User sees |
| --- | --- | --- |
| Client-only | Data or text | Conversational reply |
| Apps-only | Data plus `resourceUri` | Interactive UI |
| Combined | Either | Both, by context |

| Item | Description |
| --- | --- |
| `_meta.ui.resourceUri` | UI resource Slack fetches and renders |
| `content` | Text fallback |
| `structuredContent` | Data passed to the UI |
| `_meta.ui.csp.resourceDomains` / `connectDomains` | Allowed external origins for the resource |
| Python MIME type | `text/html;profile=mcp-app` |

## Notes

- The sample tool declares `_meta.ui.resourceUri` in its registration and returns `structuredContent`, whereas the prose and response example put `resourceUri` in the tool response. The source does not reconcile the two.
- The sample imports `@modelcontextprotocol/server` and `@modelcontextprotocol/node`, unlike the `@modelcontextprotocol/sdk` imports on the client setup page.
- The page connects with `new App(...)` from `@modelcontextprotocol/ext-apps` and `app.connect()`; see the [MCP Apps overview](https://modelcontextprotocol.io/extensions/apps/overview).
- Marketplace requirements for MCP Apps are in [Slackbot MCP client](./mcp-client.md).

## Related

- [Block Kit responses](./mcp-client-block-kit.md)
- [MCP server implementation](./mcp-client-server.md)
