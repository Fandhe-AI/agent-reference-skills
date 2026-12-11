<!-- source: https://platform.claude.com/docs/en/managed-agents/amazon-bedrock / last verified: 2026-12-10 -->

# Claude Managed Agents for Amazon Bedrock

Claude Managed Agents is available in beta on Amazon Bedrock, where AWS operates and bills it. Set up the SDK to call it there, and see the default permission policies on that platform.

## Signature / Usage

```python
from anthropic import AnthropicBedrock

client = AnthropicBedrock()
```

```typescript
import { AnthropicBedrock } from "@anthropic-ai/bedrock-sdk";

const client = new AnthropicBedrock();
```

```csharp
using Anthropic.Bedrock;

AnthropicBedrockClient client = new(
    await AnthropicBedrockCredentialsHelper.FromEnv()
    ?? throw new InvalidOperationException("AWS credentials not configured.")
);
```

```go
import (
	"context"

	"github.com/anthropics/anthropic-sdk-go/v2"
	"github.com/anthropics/anthropic-sdk-go/v2/bedrock"
)

func main() {
	client := anthropic.NewClient(
		bedrock.WithLoadDefaultConfig(context.Background()),
	)
	// ...
}
```

```java
import com.anthropic.bedrock.backends.BedrockBackend;
import com.anthropic.client.AnthropicClient;
import com.anthropic.client.okhttp.AnthropicOkHttpClient;

void main() {
    AnthropicClient client = AnthropicOkHttpClient.builder()
        .backend(BedrockBackend.fromEnv())
        .build();
}
```

```php
use Anthropic\Bedrock\Client;

$client = Client::fromEnvironment();
```

```ruby
require "anthropic"

client = Anthropic::BedrockClient.new
```

## Set up the SDK

1. **Install the SDK:** install the latest version with the commands on the Claude in Amazon Bedrock page (same packages include this client); upgrade if you already have it. This is a different client from the one in Claude in Amazon Bedrock (`bedrock-mantle`).
2. **Set your environment variables:** set `AWS_REGION` to a region where Claude Managed Agents is available. Unset `AWS_BEARER_TOKEN_BEDROCK` so the client signs your requests with your AWS credentials.
3. **Create the client** (snippets above). It sends requests to `https://bedrock.{region}.amazonaws.com/anthropic` and finds credentials through the default AWS credential chain.
   - cURL: send requests to that URL and sign each one with your AWS credentials.
   - CLI: set `ANTHROPIC_BEDROCK_REGION` to your region, because `AWS_REGION` doesn't select Amazon Bedrock in the CLI. Then use the `beta:bedrock:*` commands in the latest `ant`.
   - Ruby needs one more gem: `bundle add aws-sdk-bedrockruntime`.

## Options / Props

On Amazon Bedrock the SDK supports three Claude Managed Agents resources. Use these names, even where other guides show different ones:

| Resource | On the client |
| ----- | ----- |
| Agents | `client.beta.agents` (csharp: `client.Beta.Agents`; go: `client.Beta.Bedrock.Agents`; java: `client.beta().bedrock().agents()`; php: `$client->beta->agents`) |
| Sessions | `client.beta.sessions` (csharp: `client.Beta.Sessions`; go: `client.Beta.Bedrock.Sessions`; java: `client.beta().bedrock().sessions()`; php: `$client->beta->sessions`) |
| Memory stores | `client.beta.memory_stores` (typescript: `client.beta.memoryStores`; csharp: `client.Beta.MemoryStores`; go: `client.Beta.Bedrock.MemoryStores`; java: `client.beta().bedrock().memoryStores()`; php: `$client->beta->memoryStores`) |

These resources have their own parameter types, such as `BedrockAgentCreateParams` (csharp: `Anthropic.Models.Beta.Bedrock.Agents.BedrockAgentCreateParams`; go: `anthropic.BetaBedrockAgentNewParams`; java: `com.anthropic.models.beta.bedrock.agents.BedrockAgentCreateParams`) for creating an agent. That type requires `execution_identity` (java, php: `executionIdentity`; csharp, go: `ExecutionIdentity`). For the values that `execution_identity` and `model` (csharp, go: `Model`) take, see AWS's documentation.

## Permission policy defaults

On Amazon Bedrock, the agent toolset and MCP toolsets get their own default [permission policy](../sessions/permission-policies.md), the same for both. A toolset has no permission policy when its `default_config` (java, php: `defaultConfig`; csharp, go: `DefaultConfig`) names none or is left out.

- A toolset sent with no permission policy gets the `auto` policy, or `always_ask` where `auto` isn't available. The response's `default_config.permission_policy` shows which.
- A `configs` entry that names no policy gets the policy its toolset's `default_config` holds when the toolset is saved. Reading the agent back shows that policy. If you send those tools back and change only `default_config`, the entry keeps that policy; an entry sent again with no policy takes what `default_config` then holds.
- Under `always_ask`, no call runs without your approval; under `auto`, a call can wait for it or be denied. A client written for the Claude API (where agent toolset calls don't pause by default) should handle confirmation requests.
- Under `auto`, calls of a tool an MCP server adds later are evaluated like any others and can run without your approval. If a person must approve a toolset's calls, set its `default_config.permission_policy` to `always_ask`, and also on each `configs` entry that shows another policy when you read the agent back (an entry's own policy overrides its toolset's).
- Set a `permission_policy` on at least one custom tool. Otherwise `agent.custom_tool_use` events have no `evaluated_permission` field.
- For agents created in the Amazon Bedrock console, see AWS's documentation for the values the console sets.

## Notes

- Beta on Amazon Bedrock: AWS operates and bills it; you send requests to Amazon Bedrock signed with your AWS credentials, so access is controlled with IAM. The agent's built-in tools run in your own AWS account or on your own machine.
- Works with other AWS services: when built-in tools run on Amazon Bedrock AgentCore Runtime in your account, each session gets its own container; agents reach MCP tools through Amazon Bedrock AgentCore Gateway, which controls access with IAM roles you define; Amazon EventBridge can run agents on a schedule.
- Differences from the Claude API version: only agents, sessions, and memory stores are supported on this client; agents require `execution_identity`; permission defaults differ (`auto` / `always_ask` above). AWS's documentation (https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock.html) covers account setup, creating an agent, running a session, and lists where the Bedrock API differs from the Anthropic-hosted service.
- Source: https://platform.claude.com/docs/en/managed-agents/amazon-bedrock.md (fetched 2026-12-10).

## Related

- [Overview](./overview.md)
- [Permission policies](../sessions/permission-policies.md)
