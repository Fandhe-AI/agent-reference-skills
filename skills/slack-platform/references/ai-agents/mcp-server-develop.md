---
source: https://docs.slack.dev/ai/slack-mcp-server/developing
---

# Call the Slack MCP server from an app

Pass the Slack MCP server to an LLM API call as a tool, authorized with the invoking user's token.

## Signature / Usage

OpenAI Responses API (sample app):

> **Warning**: `require_approval: 'never'` lets the model call Slack tools with the user's token, including writes such as sending messages, without asking. Content in the thread history can steer it (prompt injection). Before real use, grant only the user scopes needed and require confirmation for actions that change data.

```js
    const llmResponse = await openai.responses.create({
        model: 'gpt-4o-mini',
        input: `System: ${DEFAULT_SYSTEM_CONTENT}\n\n${parsedThreadHistory}\nUser: ${message.text}`,
        tools: [
            {
                type: 'mcp',
                server_label: 'slack',
                server_url: 'https://mcp.slack.com/mcp',
                headers: {
                    Authorization: `Bearer ${context.userToken}`,
                },
                require_approval: 'never',
            },
        ],
        stream: true,
    });
```

The source also sketches an Anthropic Messages API call; it is left out here, see the [developing page](https://docs.slack.dev/ai/slack-mcp-server/developing).

Manifest parts relevant to user-token access:

```json
{
  "oauth_config": {
      "redirect_urls": [
          "https://example.ngrok-free.app/slack/oauth_redirect"
      ],
      "scopes": {
          "user": [
              "chat:write",
              "canvases:write"
          ],
          "bot": [
              "assistant:write",
              "channels:history",
              "chat:write",
              "groups:history",
              "im:history",
              "mpim:history"
          ]
      }
  }
}
```

## Options / Props

| Step | Action |
| --- | --- |
| Create app | From the [sample manifest](https://github.com/slack-samples/bolt-js-slack-mcp-server/blob/main/manifest.json) |
| Enable MCP | **Agents** sidebar: toggle on **Slack Model Context Protocol (MCP) Server** |
| Scopes | Add the [user scopes for the tools](./mcp-server.md) you use |
| Redirect URL | Required for OAuth, hence for user tokens |
| Install link | Set `SLACK_INSTALL_URL` (redirect base plus `install`); every user installs through it |
| Events | Set the Event Subscriptions URL to the base plus `/events` |

Run the [sample app](https://github.com/slack-samples/bolt-js-slack-mcp-server) after filling `.env` (from `.env.sample`, including an OpenAI key):

```sh
# Install dependencies
npm install

# Run Bolt server
npm start
```

## Notes

- Each LLM provider formats MCP server entries differently; check its documentation.
- Corrected from the official docs: the Anthropic snippet is omitted. It names `claude-sonnet-4-20250514`, a retired model, passes no token for the Slack server and calls a beta API without a beta flag.
- The sample manifest uses `assistant_view` and assistant thread events. For the current agent surface see [agent development](https://docs.slack.dev/ai/developing-agents).
- The sample's user scopes include `canvases:write` but not `canvases:read`, although the scope table lists both for canvas create/update.

## Related

- [Slack MCP server](./mcp-server.md)
- [Connect MCP clients](./mcp-server-connect.md)
