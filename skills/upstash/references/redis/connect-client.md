# Connect a TCP Client (go-redis / redigo / redis-rs / fred)

The console shows an **Endpoint**, **Port**, and **Token** for each database. TCP Redis clients need only those three; the token is also the database password.

## Signature / Usage

Go and Rust clients connect over TCP with TLS, using a `rediss://` URL:

```text
rediss://default:YOUR_TOKEN@YOUR_ENDPOINT:YOUR_PORT
```

### go-redis

```shell
go get github.com/redis/go-redis/v9
```

`redis.ParseURL` reads the URL, and the `rediss://` scheme turns on TLS:

```go main.go
package main

import (
	"context"
	"fmt"
	"os"

	"github.com/redis/go-redis/v9"
)

func main() {
	ctx := context.Background()

	opt, err := redis.ParseURL(os.Getenv("REDIS_URL"))
	if err != nil {
		panic(err)
	}
	rdb := redis.NewClient(opt)
	defer rdb.Close()

	if err := rdb.Set(ctx, "foo", "bar", 0).Err(); err != nil {
		panic(err)
	}

	value, err := rdb.Get(ctx, "foo").Result()
	if err != nil {
		panic(err)
	}
	fmt.Println(value)
}
```

Connection pool settings (set them before `redis.NewClient`, and add `"time"` to the imports):

```go
opt, err := redis.ParseURL(os.Getenv("REDIS_URL"))
if err != nil {
	panic(err)
}

opt.PoolSize = 20                     // base size of the main pool
opt.MaxActiveConns = 20               // never more than 20 main-pool connections; more callers wait
opt.MinIdleConns = 2                  // keep a few open so requests skip the handshake
opt.ConnMaxIdleTime = 5 * time.Minute // close connections that sit idle longer
opt.PipelinePoolSize = -1             // run pipelines on the same pool (see below)

rdb := redis.NewClient(opt)
```

### redigo

```go
func main() {
  c, err := redis.Dial("tcp", "YOUR_ENDPOINT:YOUR_PORT", redis.DialUseTLS(true))
  if err != nil {
      panic(err)
  }

  _, err = c.Do("AUTH", "YOUR_TOKEN")
  if err != nil {
      panic(err)
  }

  _, err = c.Do("SET", "foo", "bar")
  if err != nil {
      panic(err)
  }

  value, err := redis.String(c.Do("GET", "foo"))
  if err != nil {
      panic(err)
  }

  println(value)
}
```

### redis-rs

```toml Cargo.toml
[dependencies]
redis = { version = "1.8", features = ["tokio-rustls-comp", "tls-rustls-webpki-roots", "connection-manager"] }
rustls = "0.23"
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
```

```rust src/main.rs
use redis::AsyncCommands;

#[tokio::main]
async fn main() -> redis::RedisResult<()> {
    // Pick the crypto backend for TLS once, before the first connection.
    rustls::crypto::aws_lc_rs::default_provider()
        .install_default()
        .expect("could not install the rustls crypto provider");

    let client = redis::Client::open("rediss://default:YOUR_TOKEN@YOUR_ENDPOINT:YOUR_PORT")?;

    // A ConnectionManager reconnects on its own and is cheap to clone,
    // so create one at startup and share it across tasks.
    let mut con = client.get_connection_manager().await?;

    let _: () = con.set("foo", "bar").await?;
    let value: String = con.get("foo").await?;
    println!("{value}");
    Ok(())
}
```

### fred

```toml Cargo.toml
[dependencies]
fred = { version = "10", features = ["enable-rustls"] }
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
```

```rust src/main.rs
use fred::prelude::*;

#[tokio::main]
async fn main() -> Result<(), Error> {
    let config = Config::from_url("rediss://default:YOUR_TOKEN@YOUR_ENDPOINT:YOUR_PORT")?;
    let pool = Builder::from_config(config).build_pool(4)?;
    pool.init().await?;

    let _: () = pool.set("foo", "bar", None, None, false).await?;
    let value: String = pool.get("foo").await?;
    println!("{value}");

    pool.quit().await?;
    Ok(())
}
```

## Options / Props

| In the Upstash Console | In your Redis client | Placeholder |
| --- | --- | --- |
| Endpoint | Host / address | `YOUR_ENDPOINT` |
| Port | Port | `YOUR_PORT` |
| Token | Password | `YOUR_TOKEN` |

| redis-rs Cargo feature | Effect |
| --- | --- |
| `tokio-rustls-comp` | TLS for the Tokio runtime |
| `tls-rustls-webpki-roots` | Bundles root certificates, so TLS works in slim containers with no CA bundle |
| `connection-manager` | Adds a connection that reconnects by itself |

## Notes

- There is no separate password: the token is the password. The read-only token is the password of the read-only `default_ro` user (console **Connect** → **TCP** tab, **Read-Only Token**)
- `UPSTASH_REDIS_REST_URL` / `UPSTASH_REDIS_REST_TOKEN` are for the HTTP-based `@upstash/redis` SDK; TCP clients do not use them
- TLS is enabled by default and cannot be disabled
- A `redis.Client` is a connection pool safe for concurrent use: create it once and share it. `PoolSize` (10 per CPU by default) is the base size and `MaxActiveConns` the hard cap; every open connection counts toward the database's concurrent connection limit
- Since go-redis v9.24, pipelines use a second pool of up to `PipelinePoolSize` connections (10 by default) on top of `PoolSize`; `PipelinePoolSize = -1` keeps pipelines in the main pool. Each active `Subscribe` holds one more connection
- On AWS Lambda and similar platforms each instance serves one request at a time, so a pool of 1 or 2 is enough
- The `rustls` dependency turns on its aws-lc-rs crypto backend; without it rustls panics with "Could not automatically determine the process-level CryptoProvider". To use OpenSSL instead, replace the TLS features with `tokio-native-tls-comp` and drop `rustls` and the `install_default()` call
- A redis-rs `ConnectionManager` multiplexes every command over one TLS connection and clones share it, so no pool is needed; for several connections (for example blocking commands such as `BLPOP`) enable the `bb8` feature
- fred turns on TLS when the URL starts with `rediss://` and a TLS feature is enabled; `enable-rustls` reads the system CA certificates, so install `ca-certificates` in slim images. `build_pool(4)` opens four connections used round-robin; `build()` makes a single client
- Cloudflare Workers and other WebAssembly runtimes can't open raw TCP connections the way these clients need: call the REST API instead
- Source: https://upstash.com/docs/redis/howto/connect-client (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Connection & Authentication](./connection-auth.md)
- [Go Quickstart](./quickstart-go.md)
- [Rust Quickstart](./quickstart-rust.md)
- [Rust on Cloudflare Workers](./quickstart-rust-cloudflare-workers.md)
- [REST API](./rest-api.md)
