# Quickstart: Rust (redis-rs)

Use Upstash Redis from Rust over TCP + TLS with redis-rs: an Axum server (cache, counter, rate limit) and an AWS Lambda function built with cargo-lambda. One `ConnectionManager` is shared by all requests.

## Signature / Usage

### Axum server

```toml Cargo.toml
[dependencies]
axum = "0.8"
redis = { version = "1.8", features = ["tokio-rustls-comp", "tls-rustls-webpki-roots", "connection-manager"] }
rustls = "0.23"
serde = { version = "1", features = ["derive"] }
serde_json = "1"
tokio = { version = "1", features = ["macros", "rt-multi-thread", "time"] }
```

```rust src/main.rs
use std::{net::SocketAddr, time::Duration};

use axum::{
    Json, Router,
    extract::{ConnectInfo, Path, State},
    http::{HeaderMap, StatusCode},
    routing::get,
};
use redis::{AsyncCommands, aio::ConnectionManager};
use serde::{Deserialize, Serialize};

#[derive(Serialize, Deserialize)]
struct Product {
    id: String,
    name: String,
    price: f64,
}

#[derive(Serialize)]
struct ProductResponse {
    source: &'static str,
    data: Product,
}

type AppError = (StatusCode, String);

fn internal_error(err: impl std::fmt::Display) -> AppError {
    (StatusCode::INTERNAL_SERVER_ERROR, err.to_string())
}

// Stand-in for a slow database or third-party API
async fn get_product_from_db(id: &str) -> Product {
    tokio::time::sleep(Duration::from_millis(500)).await;
    Product {
        id: id.to_string(),
        name: format!("Product {id}"),
        price: 19.99,
    }
}

async fn get_product(
    State(mut redis): State<ConnectionManager>,
    Path(id): Path<String>,
) -> Result<Json<ProductResponse>, AppError> {
    let key = format!("product:{id}");

    let cached: Option<String> = redis.get(&key).await.map_err(internal_error)?;
    if let Some(json) = cached {
        let data = serde_json::from_str(&json).map_err(internal_error)?;
        return Ok(Json(ProductResponse { source: "cache", data }));
    }

    let product = get_product_from_db(&id).await;
    let json = serde_json::to_string(&product).map_err(internal_error)?;
    let _: () = redis.set_ex(&key, json, 60).await.map_err(internal_error)?;

    Ok(Json(ProductResponse {
        source: "database",
        data: product,
    }))
}

async fn count_visit(State(mut redis): State<ConnectionManager>) -> Result<String, AppError> {
    let count: i64 = redis.incr("visits", 1).await.map_err(internal_error)?;
    Ok(format!("Hello, visitor number {count}!"))
}

/// Fixed window rate limit: allows `limit` requests per `window_secs` for each id.
async fn is_allowed(
    redis: &mut ConnectionManager,
    id: &str,
    limit: i64,
    window_secs: i64,
) -> redis::RedisResult<bool> {
    let key = format!("ratelimit:{id}");
    let (count,): (i64,) = redis::pipe()
        .atomic()
        .incr(&key, 1)
        .expire(&key, window_secs)
        .arg("NX") // start the window on the first request only
        .ignore()
        .query_async(redis)
        .await?;
    Ok(count <= limit)
}

async fn limited(
    State(mut redis): State<ConnectionManager>,
    ConnectInfo(peer): ConnectInfo<SocketAddr>,
    headers: HeaderMap,
) -> Result<&'static str, AppError> {
    // Trust Fly-Client-IP only on Fly.io, where Fly Proxy sets it. Anywhere else
    // a client can send the header itself, so use the socket's peer address.
    let fly_client_ip = std::env::var_os("FLY_APP_NAME")
        .and_then(|_| headers.get("fly-client-ip"))
        .and_then(|value| value.to_str().ok());
    let ip = match fly_client_ip {
        Some(ip) => ip.to_string(),
        None => peer.ip().to_string(),
    };

    if !is_allowed(&mut redis, &ip, 10, 60).await.map_err(internal_error)? {
        return Err((StatusCode::TOO_MANY_REQUESTS, "Too many requests".to_string()));
    }
    Ok("You are within the limit.")
}

#[tokio::main]
async fn main() {
    // Pick the crypto backend for TLS once, before the first connection.
    rustls::crypto::aws_lc_rs::default_provider()
        .install_default()
        .expect("could not install the rustls crypto provider");

    let url = std::env::var("REDIS_URL").expect("REDIS_URL is not set");
    let client = redis::Client::open(url).expect("REDIS_URL is not a valid Redis URL");
    let redis = client
        .get_connection_manager()
        .await
        .expect("could not connect to Redis");

    let app = Router::new()
        .route("/", get(count_visit))
        .route("/products/{id}", get(get_product))
        .route("/limited", get(limited))
        .with_state(redis);

    let port = std::env::var("PORT").unwrap_or_else(|_| "8080".to_string());
    let listener = tokio::net::TcpListener::bind(format!("0.0.0.0:{port}"))
        .await
        .unwrap();
    println!("Listening on port {port}");
    axum::serve(listener, app.into_make_service_with_connect_info::<SocketAddr>())
        .await
        .unwrap();
}
```

```shell
REDIS_URL="rediss://default:YOUR_TOKEN@YOUR_ENDPOINT:6379" cargo run
```

### AWS Lambda

```toml Cargo.toml
[dependencies]
lambda_http = "1"
redis = { version = "1.8", features = ["tokio-rustls-comp", "tls-rustls-webpki-roots", "connection-manager"] }
rustls = "0.23"
serde_json = "1"
tokio = { version = "1", features = ["macros"] }
```

```rust src/main.rs
use lambda_http::{Body, Error, Request, Response, run, service_fn};
use redis::{AsyncCommands, aio::ConnectionManager};
use serde_json::json;

async fn handler(mut redis: ConnectionManager, _event: Request) -> Result<Response<Body>, Error> {
    let count: i64 = redis.incr("lambda:counter", 1).await?;

    let response = Response::builder()
        .status(200)
        .header("content-type", "application/json")
        .body(json!({ "count": count }).to_string().into())?;
    Ok(response)
}

#[tokio::main]
async fn main() -> Result<(), Error> {
    // Pick the crypto backend for TLS once, before the first connection.
    rustls::crypto::aws_lc_rs::default_provider()
        .install_default()
        .expect("could not install the rustls crypto provider");

    // Runs once per execution environment: warm invocations reuse the connection
    // while it stays open.
    let client = redis::Client::open(std::env::var("REDIS_URL")?)?;
    let redis = client.get_connection_manager().await?;

    run(service_fn(|event| handler(redis.clone(), event))).await
}
```

Add `.env` to `.gitignore` before saving the connection string in it, then run locally and deploy:

```shell
echo ".env" >> .gitignore
```

```shell
cargo lambda watch --env-file .env
```

```shell
cargo lambda build --release --arm64
cargo lambda deploy --env-file .env --enable-function-url
```

## Options / Props

| Route (Axum example) | Behavior |
| --- | --- |
| `/` | Counts visits with `INCR` |
| `/products/{id}` | Cache-aside with a 60 second TTL (`SET ... EX 60`) |
| `/limited` | Fixed window limit: `INCR` + `EXPIRE ... NX` in one `MULTI` / `EXEC`, 10 requests per minute per client IP |

## Notes

- No connection pool is needed: `ConnectionManager` multiplexes commands over one connection and cloning it is cheap. Blocking commands such as `BLPOP` or `SUBSCRIBE` need their own connection (`bb8` feature or a dedicated one)
- When the connection drops, the command that finds it broken fails and the manager reconnects for later ones. Retry only commands that are safe to run twice (a retried `INCR` can count twice)
- The example trusts `Fly-Client-IP` only when `FLY_APP_NAME` is set; elsewhere it uses the socket peer address. Behind another proxy, read the header that proxy sets, only when requests can reach the app through that proxy alone
- Lambda prerequisites: Rust, cargo-lambda, and AWS credentials configured for the AWS CLI
- Lambda: the connection is opened once per execution environment; each concurrent environment holds one connection
- `cargo lambda deploy --enable-function-url` creates a **public** function URL
- On Cloudflare Workers use the REST API instead (see Rust on Cloudflare Workers)
- Source: https://upstash.com/docs/redis/quickstarts/rust-axum (fetched 2026-12-24 from upstash/docs `1edb649b`)
- Source: https://upstash.com/docs/redis/quickstarts/rust-aws-lambda (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Connect a TCP Client](./connect-client.md)
- [Rust on Cloudflare Workers](./quickstart-rust-cloudflare-workers.md)
- [Go Quickstart](./quickstart-go.md)
