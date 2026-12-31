---
source: https://docs.slack.dev/ai/slackbot-mcp-client
---

# MCP server for Slackbot

Verify Slack's request signature on your `/mcp` route and, with Slack identity auth, read the caller from `_meta.slack`.

## Signature / Usage

Signature check in a Bolt for JavaScript custom route (imports from `@slack/bolt`):

Adapted (not in the official docs): the signing secret is passed as is, not through a template string.

```javascript
        const chunks = [];
        for await (const chunk of req) {
          chunks.push(chunk);
        }
        const rawBody = Buffer.concat(chunks).toString();

        if (
          !isValidSlackRequest({
            signingSecret: process.env.SLACK_SIGNING_SECRET,
            headers: /** @type {any} */ (req.headers),
            body: rawBody,
          })
        ) {
          res.writeHead(401, { "Content-Type": "application/json" });
          return res.end(
            JSON.stringify({
              jsonrpc: "2.0",
              error: { code: -32600, message: "Invalid request" },
              id: null,
            }),
          );
        }

        const body = JSON.parse(rawBody);
        const server = createServer(app.client, installationStore, app.logger);
        const transport = new StreamableHTTPServerTransport({
          sessionIdGenerator: undefined,
        });
        await server.connect(transport);
        await transport.handleRequest(req, res, body);
```

Inside the tool handler, read the caller:

```javascript
      const slack = /** @type {any} */ (_meta?.slack);
```

Then load the bot token from your installation store. Look up the workspace installation by `team_id` or the org installation by `enterprise_id`, according to the `is_enterprise_install` value you stored from the OAuth response.

A `tools/call` request from a standalone workspace:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "get_profile_card",
    "arguments": {
      "user_id": "U0101010101"
    },
    "_meta": {
      "slack": {
        "user_id": "U01234ABCDE",
        "team_id": "T01234ABCDE",
        "enterprise_id": null
      }
    }
  }
}
```

## Options / Props

### `_meta.slack`

| Field | Type | Description |
| --- | --- | --- |
| `user_id` | `string` | Invoking user; usable with `users.info` |
| `team_id` | `string \| null` | Workspace ID; `null` for an Enterprise org user unless resolved to a workspace with the app installed |
| `enterprise_id` | `string \| null` | Org ID; `null` for a standalone workspace |

### Caller scenarios

| Scenario | `team_id` | `enterprise_id` |
| --- | --- | --- |
| Standalone workspace | set | `null` |
| Enterprise org, resolved to a workspace | set | set |
| Enterprise org, unresolved | `null` | set |

## Notes

- Corrected from the official docs: the source wraps the secret in a template string, so an unset variable becomes the known text `undefined` and forged signatures would pass. With the plain value, `isValidSlackRequest` returns `false` when the secret is missing.
- Omitted: the source's `fetchInstallation` call, which sets `isEnterpriseInstall` whenever `enterprise_id` is present. A workspace inside an Enterprise org also has an `enterprise_id`, so an app installed on that workspace alone would not find its token.
- Always verify `X-Slack-Signature` before trusting `_meta.slack`; anyone reaching the endpoint can forge it. Slack signs requests for every auth type, including no auth, and attaches `_meta.slack` for all of them, so its presence proves nothing.
- The doc says to handle a `null` `team_id`, but its sample tool rejects calls without `team_id`, which excludes unresolved org users.
- Full examples: [JavaScript](https://github.com/slack-samples/bolt-js-examples/tree/main/ai/slackbot-mcp-client) and [Python](https://github.com/slack-samples/bolt-python-examples/tree/main/ai/slackbot-mcp-client). Python uses `SignatureVerifier.is_valid_request` in ASGI middleware around the MCP app.
- Local testing uses `ngrok http 3000` and putting the URL in the manifest, then installing the app. Variables: `SLACK_CLIENT_ID`, `SLACK_CLIENT_SECRET`, `SLACK_SIGNING_SECRET`, `SLACK_STATE_SECRET`, `BASE_URL`, `PORT`.

## Related

- [Slackbot MCP client](./mcp-client.md)
- [Block Kit responses](./mcp-client-block-kit.md)
