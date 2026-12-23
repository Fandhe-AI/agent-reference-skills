---
source: https://opencode.ai/docs/build/ai/rust/
---

# Rust

Call models from Rust with opencode-ai, the Rust port of @opencode/ai.

## Signature / Usage

`opencode-ai` is the Rust port of `@opencode/ai`, with the same providers. Its
calls are async, so run them in a runtime such as Tokio. It needs Rust 1.88 or
later.

```sh
cargo add opencode-ai
```

### Generate text

`OpenAi::from_env()` reads `OPENAI_API_KEY`. Create a `Client` and pass a
request to `client.text`:

```rust
use opencode_ai::providers::openai::OpenAi;
use opencode_ai::{Client, Request, Result};

let client = Client::default_http();
let model = OpenAi::from_env().model("gpt-4.1-mini");
let answer = client
    .text(Request::prompt(
        model,
        "Name the largest planet in one word.",
    ))
    .await?;
println!("{answer}");
```

### Stream text

`client.stream` returns the response as events. Text arrives in
`StreamEvent::TextDelta` events:

```rust
use opencode_ai::providers::openai::OpenAi;
use opencode_ai::{Client, Request, Result, StreamEvent};

let client = Client::default_http();
let model = OpenAi::from_env().model("gpt-4.1-mini");
let mut stream = client
    .stream(Request::prompt(model, "Count from 1 to 5."))
    .await?;

while let Some(event) = stream.next().await {
    if let StreamEvent::TextDelta(delta) = event? {
        print!("{}", delta.text);
    }
}
```

See [docs.rs](https://docs.rs/opencode-ai) for tools, media, and the full API.

## Notes

- The examples are excerpts: `.await?` needs an `async` function that returns a `Result`, run in a runtime such as Tokio.
- The crate has its own version numbers. crates.io lists `opencode-ai` 0.1.1 (2026-12-23), not 2.6.7.
- Source: https://opencode.ai/docs/build/ai/rust/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)

## Related

- [AI overview](./overview.md)
