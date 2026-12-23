# Quickstart: Rust on Cloudflare Workers (workers-rs)

A Worker can't keep the long-lived TCP connection that Rust Redis clients expect, so call the Upstash Redis REST API with `fetch` from workers-rs. Only `worker` and `serde_json` are needed.

## Signature / Usage

```toml Cargo.toml
[package]
name = "upstash-redis-worker"
version = "0.1.0"
edition = "2021"

[lib]
crate-type = ["cdylib"]

[dependencies]
worker = "0.9"
serde_json = "1"
```

```toml wrangler.toml
name = "upstash-redis-worker"
main = "build/index.js"
compatibility_date = "2026-12-01"

[build]
command = "cargo install -q \"worker-build@^0.9\" && worker-build --release"
```

```rust src/lib.rs
use serde_json::{Value, json};
use worker::*;

/// A small client for the Upstash Redis REST API.
struct UpstashRedis {
    url: String,
    token: String,
}

impl UpstashRedis {
    fn from_env(env: &Env) -> Result<Self> {
        Ok(Self {
            url: env.secret("UPSTASH_REDIS_REST_URL")?.to_string(),
            token: env.secret("UPSTASH_REDIS_REST_TOKEN")?.to_string(),
        })
    }

    async fn send(&self, path: &str, body: &Value) -> Result<Value> {
        let headers = Headers::new();
        headers.set("Authorization", &format!("Bearer {}", self.token))?;

        let mut init = RequestInit::new();
        init.with_method(Method::Post)
            .with_headers(headers)
            .with_body(Some(body.to_string().into()));

        let request = Request::new_with_init(&format!("{}{path}", self.url), &init)?;
        Fetch::Request(request).send().await?.json().await
    }

    /// Runs one command, e.g. `["INCR", "counter"]`.
    async fn command(&self, command: Value) -> Result<Value> {
        reply_result(self.send("", &command).await?)
    }

    /// Runs several commands in one HTTP request.
    async fn pipeline(&self, commands: Value) -> Result<Vec<Value>> {
        match self.send("/pipeline", &commands).await? {
            Value::Array(replies) => replies.into_iter().map(reply_result).collect(),
            other => Err(reply_result(other)
                .err()
                .unwrap_or_else(|| Error::RustError("unexpected pipeline response".into()))),
        }
    }
}

/// Turns `{"result": ...}` into Ok and `{"error": "..."}` into Err.
fn reply_result(reply: Value) -> Result<Value> {
    if let Some(error) = reply.get("error").and_then(Value::as_str) {
        return Err(Error::RustError(error.to_string()));
    }
    Ok(reply.get("result").cloned().unwrap_or(Value::Null))
}

#[event(fetch)]
async fn fetch(req: Request, env: Env, _ctx: Context) -> Result<Response> {
    let redis = UpstashRedis::from_env(&env)?;

    match req.path().as_str() {
        "/" => {
            let count = redis.command(json!(["INCR", "counter"])).await?;
            Response::from_json(&json!({ "count": count }))
        }
        "/pipeline" => {
            let replies = redis
                .pipeline(json!([
                    ["SET", "greeting", "hello", "EX", 60],
                    ["GET", "greeting"],
                    ["TTL", "greeting"]
                ]))
                .await?;
            Response::from_json(&replies)
        }
        _ => Response::error("Not found", 404),
    }
}
```

Local development secrets (add `.dev.vars` to `.gitignore`), then deploy:

```shell .dev.vars
UPSTASH_REDIS_REST_URL="https://YOUR_ENDPOINT.upstash.io"
UPSTASH_REDIS_REST_TOKEN="YOUR_TOKEN"
```

```shell
npx wrangler dev
```

```shell
npx wrangler secret put UPSTASH_REDIS_REST_URL
npx wrangler secret put UPSTASH_REDIS_REST_TOKEN
```

```shell
npx wrangler deploy
```

## Options / Props

| Endpoint | Behavior |
| --- | --- |
| Database URL (POST a JSON array) | Runs one command, returns `{"result": ...}` or `{"error": "..."}` |
| `/pipeline` | Several commands in one request, run in order, one reply each; **not** atomic |
| `/multi-exec` | Same array, run atomically |

## Notes

- Why REST: no connections to open or pool, `fetch` is built in (small Wasm binary), and any HTTP client can send the same JSON array format
- Prerequisites: the `wasm32-unknown-unknown` Rust target and Node.js for Wrangler
- For long-running servers a TCP client is the better fit
- Source: https://upstash.com/docs/redis/quickstarts/rust-cloudflare-workers (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [REST API](./rest-api.md)
- [Rust Quickstart](./quickstart-rust.md)
- [Pipelining & Transactions](./pipelining-transactions.md)
