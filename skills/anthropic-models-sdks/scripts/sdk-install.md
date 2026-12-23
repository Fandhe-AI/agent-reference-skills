<!-- source: https://platform.claude.com/docs/en/cli-sdks-libraries/overview / last verified: 2026-12-23 -->

# SDK install

Claude API 公式クライアント SDK 8 言語（Rust は beta）のインストールコマンドと最小初期化スニペット。

## Python

Python 3.10 以降が必要。

```bash
pip install anthropic
# Extras: pip install "anthropic[bedrock]" / "[vertex]" / "[aws]" / "[aiohttp]"
```

```python
import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

message = client.messages.create(
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
    model="claude-opus-5-6",
)
```

## TypeScript

```bash
npm install @anthropic-ai/sdk
```

```typescript
const client = new Anthropic({
  apiKey: process.env["ANTHROPIC_API_KEY"]
});

const message = await client.messages.create({
  max_tokens: 1024,
  messages: [{ role: "user", content: "Hello, Claude" }],
  model: "claude-opus-5-6"
});
```

## Java

```kotlin
// Gradle
implementation("com.anthropic:anthropic-java:3.27.0")
```

```java
import com.anthropic.client.AnthropicClient;
import com.anthropic.client.okhttp.AnthropicOkHttpClient;
import com.anthropic.models.messages.MessageCreateParams;
import com.anthropic.models.messages.Model;

AnthropicClient client = AnthropicOkHttpClient.fromEnv();

MessageCreateParams params = MessageCreateParams.builder()
  .maxTokens(1024L)
  .addUserMessage("Hello, Claude")
  .model(Model.CLAUDE_OPUS_5_6)
  .build();

client.messages().create(params);
```

## Go

```bash
go get github.com/anthropics/anthropic-sdk-go/v2
```

```go
package main

import (
	"context"
	"fmt"

	"github.com/anthropics/anthropic-sdk-go/v2"
	"github.com/anthropics/anthropic-sdk-go/v2/option"
)

func main() {
	client := anthropic.NewClient(
		option.WithAPIKey("my-anthropic-api-key"),
	)
	message, err := client.Messages.New(context.TODO(), anthropic.MessageNewParams{
		MaxTokens: 1024,
		Messages: []anthropic.MessageParam{
			anthropic.NewUserMessage(anthropic.NewTextBlock("What is a quaternion?")),
		},
		Model: anthropic.ModelClaudeOpus5_6,
	})
	if err != nil {
		panic(err.Error())
	}
	fmt.Println(message.Content)
}
```

## Ruby

```bash
bundle add anthropic
```

```ruby
anthropic = Anthropic::Client.new(
  api_key: ENV["ANTHROPIC_API_KEY"]
)

message = anthropic.messages.create(
  max_tokens: 1024,
  messages: [{role: "user", content: "Hello, Claude"}],
  model: Anthropic::Model::CLAUDE_OPUS_5_6
)
```

## C# (.NET)

```bash
dotnet add package Anthropic
```

```csharp
using Anthropic;
using Anthropic.Models.Messages;

AnthropicClient client = new();

MessageCreateParams parameters = new()
{
    MaxTokens = 1024,
    Messages = [ new() { Role = Role.User, Content = "Hello, Claude" } ],
    Model = Model.ClaudeOpus5_6,
};

var message = await client.Messages.Create(parameters);
```

## PHP

```bash
composer require "anthropic-ai/sdk" "guzzlehttp/guzzle:^7"
```

```php
$client = new Client();

$message = $client->messages->create(
    maxTokens: 1024,
    messages: [['role' => 'user', 'content' => 'Hello, Claude']],
    model: 'claude-opus-5-6',
);
```

## Rust (beta)

Rust 1.94.1 以降が必要。1.0 未満のマイナーリリースには破壊的変更が含まれ得る。

```bash
cargo add anthropic
cargo add tokio --features macros,rt-multi-thread
```

```rust
use anthropic::Client;
use anthropic::types::messages::{MessageCreateParams, MessageParam};

#[tokio::main]
async fn main() -> anthropic::Result<()> {
    let client = Client::from_env()?;

    let params = MessageCreateParams::new(
        "claude-opus-5-6",
        [MessageParam::user("Hello, Claude")],
        1024, // max_tokens
    );
    let message = client.messages().create(params).await?;
    println!("{}", message.text());
    Ok(())
}
```

## Notes

- Java / C#: API key is read from `ANTHROPIC_API_KEY` (or `AuthToken`/`ANTHROPIC_AUTH_TOKEN` as an alternative); Java also accepts the `anthropic.apiKey` system property.
- Go: `option.WithAPIKey` defaults to `ANTHROPIC_API_KEY` when omitted.
- Python / TypeScript / Ruby: the constructor shown above reads `ANTHROPIC_API_KEY` explicitly from the environment (`os.environ`, `process.env`, `ENV`).
- The Rust SDK is in beta.
- The Go SDK requires Go 1.25+.
- Latest versions (official SDK overview and `sdk-versions.json`, 2026-12-23): ant CLI 2.24.0, Python 2.25.0, TypeScript 1.25.0, C# 13.25.0, Go 2.27.0 (`github.com/anthropics/anthropic-sdk-go/v2`), Java 3.27.0, PHP 1.25.0, Ruby 2.25.0, Rust 0.5.0. Each SDK major version sends one API version by default; the first majors that use API version `2026-10-21` are Python 2.0.0, TypeScript 1.0.0, C# 13.0.0, Go 2.0.0, Java 3.0.0, PHP 1.0.0, Ruby 2.0.0 (see `https://platform.claude.com/docs/en/api/migration-2026-10-21`).
- Go: the old path `github.com/anthropics/anthropic-sdk-go` keeps resolving to the latest v1; change every import to start with `/v2`. PHP: `composer update` alone stays within the current constraint; run `composer require "anthropic-ai/sdk"`.
- Starting with those majors the SDKs and the `ant` CLI are licensed under Apache 2.0 (earlier versions remain MIT).
