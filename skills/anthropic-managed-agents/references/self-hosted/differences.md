<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/differences / last verified: 2026-12-23 -->

# Differences from the hosted service

A self-hosted Claude Managed Agents server uses the routes, event stream, and error format of the hosted service, so the SDK works with both. Before you move an application to your server, check these differences. Features such as web tools and fast mode also depend on your inference provider.

## Signature / Usage

MCP servers are off until you allow their hosts in the settings file:

```yaml
mcp:
  allowed_hostnames:
    - mcp.example.com
```

Git repositories and web tools also need a setting (see [Git repositories](./git-repositories.md) and [Web tools](./web-tools.md)).

## Options / Props

### Features that aren't available

| Feature | On your server | What to do instead |
| --- | --- | --- |
| Cloud environments | Creating one returns a `400` error. | Create a `self_hosted` environment and deploy workers for it. |
| The Messages API and other APIs outside Managed Agents | Requests return a `404` error. | Use a second SDK client that calls the Claude API or your inference provider. |
| Webhook notifications | No webhooks are sent. | Follow sessions on the event stream and have workers poll for work. |
| Session outcomes | Defining one returns a `400` error. | Describe the task in a `user.message` event. |
| Prebuilt skills (`docx`, `pdf`, `pptx`, `xlsx`) | An agent that names one is refused. | Upload the skill's source as a custom skill. |
| Workload authorization grants that Anthropic signs | Your server is its own token issuer. | Have your server sign a token for each agent (see [Agent identity](./agent-identity.md)). |
| Dreams | Requests return a `404` error. | Remove these calls from your client. |

### Features that need a server setting

These are off after you install your server. Set up the ones your application uses before you create its agents.

| Feature | Until you set it up |
| --- | --- |
| [MCP servers](./mcp-servers.md) | You can't save an agent that names an MCP server. |
| [Git repositories](./git-repositories.md) | You can't create a session with a `github_repository` resource. |
| [Web tools](./web-tools.md) | Agents with the default toolset run without web tools and you get no error. You can't save an agent that names a web tool and leaves it on. |
| [Environment variable credentials](./agent-identity.md) | You can't create an `environment_variable` credential. |
| [Files API](./files.md) | You can't upload files. Even after setup, clients can't download uploads, and workers you start yourself don't get files. On Kubernetes, sandboxes get files only after you also turn on copying. |

### Features that only your server has

| Optional feature | What you can do |
| --- | --- |
| [Choice of inference provider](./inference-provider.md) | Send model calls to the Claude API, a cloud provider, or your own model gateway. |
| [Single sign-on](./single-sign-on.md) | Accept tokens from your OpenID Connect identity provider and assign roles by group. The server API key keeps working. |
| [Secret manager](./agent-identity.md) | Store the secrets of new vault credentials in your own secret manager. |
| [Agent tokens](./agent-identity.md) | Send a short-lived, signed token with an agent's MCP calls so the receiver can verify which agent is calling. |

## Notes

- Self-hosted Claude Managed Agents (this category) means you host the whole service. This differs from `self_hosted` environments / self-hosted sandboxes (workers, see `../environments/self-hosted-sandboxes*.md`), where Anthropic hosts the service and you host only the tool-execution worker.
### Features that behave differently

- **Your server starts empty**: resources and past sessions can't be imported. Create agents, skills, vault credentials, and memory stores again and update the IDs. Resources appear in your server's console, not the Claude Console.
- Existing self-hosted sandbox workers need reconfiguring to point at your server.
- Sessions start even without a worker and stall with no error at the first call that needs one, so keep one polling each environment. MCP and web tools don't need a worker.
- Each `user.tool_confirmation` needs its own request: sending it with another confirmation, a message, or a tool result returns `400` (not for sessions with async tools).
- Sessions stay `running` during retries; `rescheduling` never appears. Watch `session.error` events whose `retry_status` type is `retrying`.
- While an agent is paused, the `status` of its open sessions is an object instead of a string; new sessions, messages, and tool confirmations return `400`.
- Under load, list requests are held for up to 60 seconds and then return `529`; retry after `retry-after-ms`, with smaller pages or fewer concurrent requests.
- Metadata keys that the server forwards for short-lived gateway tokens must be set at session creation; an update that adds, changes, or removes one returns `400`.
- Session budgets use your server's prices (default: Anthropic list prices as of your release). Set your own prices to count running time or to budget a custom model ID.
- A `url` image or document source loads only if the server calls the Claude API with no model gateway; otherwise the model gets only the URL. Use `base64` or, for documents, `text`.
- Your web and MCP settings don't cover `url` sources: the Claude API can load them from any site, even with web tools off, and a URL can carry data to its host. Check URLs from untrusted sources. An organization admin can turn off images and PDFs by URL in the Console for the organization that the server's API key belongs to.
- Workers can't return images or documents by URL (`400`). Long text in a custom tool result is cut without warning. Large documents and search results can end the session. MCP tool results over 8 MiB are refused.
- Archiving a vault or credential can leave a secret behind: a failed secret manager deletion still returns success (check the server log), and AWS Secrets Manager / Azure Key Vault keep deleted secrets for a recovery period.
- Memory stores are synced by your workers; prepare them as for memory stores in self-hosted sandboxes.
- Some failed MCP connections aren't retried (a new session may be needed). OAuth token refresh needs the token endpoint's host allowed.
- [Dynamic workflows](./dynamic-workflows.md) (beta) run agents' scripts inside your server and are on by default.
- [Scheduled deployments](./scheduled-deployments.md) have extra limits.
- With [async tools](../sessions/async-tools.md), agents make each call directly instead of writing a script. With a model gateway or Amazon Bedrock in AWS GovCloud, create sessions without async tools.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/differences.md (fetched 2026-12-23).

## Related

- [Call the API on a self-hosted server](./call-the-api.md)
- [Configuration reference](./configuration-reference.md)
- [Overview](./overview.md)
- [Inference provider](./inference-provider.md)
- [Agent identity](./agent-identity.md)
- [Single sign-on](./single-sign-on.md)
- [Console](./console.md)
- [MCP servers](./mcp-servers.md)
