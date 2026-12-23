<!-- source: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/rust / last verified: 2026-12-23 -->

# Rust SDK

Install and configure the Anthropic Rust SDK (beta) with async calls, typed requests and responses, and streaming helpers.

## Signature / Usage

Beta: minor releases before version 1.0 can include breaking changes. Requires Rust 1.94.1 or later.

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

Configure the client in code:

```rust
let client = anthropic::ClientBuilder::from_env()
    .api_key("my-anthropic-api-key")
    .build()?;
```

Request parameters (`new()` takes the required ones; optional ones have a method of the same name):

```rust
use anthropic::types::messages::{EffortLevel, OutputConfig, ThinkingConfigAdaptive};

let question = MessageParam::user("Hello, Claude");
let params = MessageCreateParams::new("claude-opus-5-6", [question], 1024)
    .system("Be brief.")
    .thinking(ThinkingConfigAdaptive::new())
    .output_config(OutputConfig::new().effort(EffortLevel::High));
let message = client.messages().create(params).await?;
```

Streaming (`create_stream()`; call `accumulate()` to also build the message):

```rust
let mut stream = client.messages().create_stream(params).accumulate().await?;
while let Some(event) = stream.try_next().await? {
    if let Some(text) = event.text_delta() {
        print!("{text}");
    }
}
let message = stream.final_message().await?;
println!("\n{} output tokens", message.usage.output_tokens);
```

Tool use (the input schema is derived from a Rust type with `schemars`):

```rust
use anthropic::types::messages::{StopReason, Tool, ToolInputSchema};

#[derive(serde::Deserialize, schemars::JsonSchema)]
struct GetWeather {
    /// The city to look up
    city: String,
}

let schema = ToolInputSchema::try_from(schemars::schema_for!(GetWeather).to_value())?;
let tool = Tool::new("get_weather", schema).description("Get the weather in a city");

let question = MessageParam::user("What's the weather in Paris?");
let mut params =
    MessageCreateParams::new("claude-opus-5-6", [question], 1024).add_tool(tool);
let mut reply = client.messages().create(&params).await?;

// Answer tool calls until Claude is done
while reply.stop_reason == Some(StopReason::ToolUse) {
    let results: Vec<_> = reply
        .tool_uses()
        .map(|call| match call.parse_input::<GetWeather>() {
            Ok(input) => call.result(format!("It's sunny in {}", input.city)),
            Err(error) => call.error_result(error.to_string()),
        })
        .collect();
    params = params
        .add_message(reply)
        .add_message(MessageParam::user(results));
    reply = client.messages().create(&params).await?;
}
println!("{}", reply.text());
```

Structured outputs (`schemars` Cargo feature):

```rust
#[derive(serde::Deserialize, schemars::JsonSchema)]
struct Order {
    product: String,
    /// Unit price in dollars
    price: f64,
}

let question = MessageParam::user("Extract the order: one notebook for $4.50");
let params = MessageCreateParams::new("claude-opus-5-6", [question], 1024);
let reply = client.messages().parse::<Order>(params).await?;

let order = reply.parsed_output?;
println!("{}: ${}", order.product, order.price);
```

Errors:

```rust
use anthropic::{ApiErrorKind, CallError};

match client.messages().create(params).await {
    Ok(message) => println!("{}", message.text()),
    Err(CallError::Api(error)) if error.kind() == ApiErrorKind::RateLimit => {
        eprintln!("Rate limited: {error}");
    }
    Err(error) => return Err(error.into()),
}
```

Retries and timeouts:

```rust
use anthropic::ClientBuilder;

// Configure the default for all requests:
let client = ClientBuilder::from_env().max_retries(0).build()?;
// Or, configure per-request:
let message = client.messages().create(params).max_retries(5).await?;
```

```rust
use anthropic::ClientBuilder;
use std::time::Duration;

// Configure the default for all requests:
let client = ClientBuilder::from_env()
    .timeout(Duration::from_secs(60))
    .build()?;
// Or, configure per-request:
let message = client
    .messages()
    .create(params)
    .timeout(Duration::from_secs(20))
    .await?;
```

Pagination and file uploads:

```rust
use anthropic::types::models::ModelListParams;

let mut models = client.models().list(ModelListParams::new()).auto_pager();
while let Some(model) = models.try_next().await? {
    println!("{}", model.id);
}
```

```rust
use anthropic::Upload;
use anthropic::types::messages::DocumentBlockParam;

// From disk:
let upload = Upload::from_path("report.pdf")
    .await?
    .content_type("application/pdf");
// Or, from memory:
let upload = Upload::from_bytes("Crabs walk sideways.", "notes.txt").content_type("text/plain");

let file = client.files().upload(upload).await?;
let document = DocumentBlockParam::from_file_id(&file.id);
```

Middleware (see [SDK middleware](./middleware.md)):

```rust
use anthropic::{ClientBuilder, middleware};

let log = middleware::from_fn(|request, next| async move {
    let response = next.run(request).await?;
    println!("{}", response.status());
    Ok(response)
});
let client = ClientBuilder::from_env().middleware(log).build()?;
```

## Options / Props

| Cargo feature | What it adds |
|------|------|
| `admin` | The Admin API |
| `schemars` | JSON schemas derived from your types, for structured outputs |
| `bedrock`, `aws`, `vertex`, `google-cloud`, `foundry` | Clients for cloud platforms |
| `opentelemetry-0_33` | OpenTelemetry spans |
| `test-util` | A mock client for tests |
| `native-tls` | The system's TLS library in place of rustls |

Enable with `cargo add anthropic --features <feature>`.

| Platform | Feature | Module under `anthropic::platforms` |
|------|------|------|
| Amazon Bedrock (`bedrock-mantle`) | `bedrock` | `bedrock_mantle` |
| Amazon Bedrock (`bedrock-runtime`) | `bedrock` | `bedrock` |
| Claude Platform on AWS | `aws` | `aws` |
| Claude Models on Google Cloud (Google managed) | `vertex` | `vertex` |
| Claude Models on Google Cloud (Anthropic managed) | `google-cloud` | `google_cloud` |
| Microsoft Foundry | `foundry` | `foundry` |

## Notes

- Latest version: `0.5.0` (crates.io `anthropic`; also `rust` in `https://platform.claude.com/docs/sdk-versions.json`). The official overview's "Latest versions" table has no Rust row.
- This version of the SDK sends API version `2026-10-21`.
- By default the SDK retries connection errors, timeouts, 408, 409, 429, and 5xx up to two times, honouring `x-should-retry` and `retry-after`. Some create methods (for example message batch creation) are retried only after a 429 or a connection failure, to avoid duplicates.
- Requests time out after 10 minutes by default. Stream replies with a large `max_tokens`; the SDK returns an error if they aren't streamed.
- A failed call returns `CallError`; `CallError::Decode` means a response didn't match its type (`unvalidated()` reads it field by field).
- A personal or service account key scoped to the organization needs the `anthropic-workspace-id` header.
- Logging uses the `tracing` crate (`RUST_LOG=anthropic=debug`); review such logs before sharing them.
- Source: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/rust (retrieved 2026-12-23). Repository: https://github.com/anthropics/anthropic-sdk-rust

## Related

- [CLI, SDKs, and libraries](./overview.md)
- [Go SDK](./sdk-go.md)
- [SDK middleware](./middleware.md)
