# Quickstart: Go (go-redis)

Use Upstash Redis from Go over TCP + TLS with go-redis: a `net/http` server, an AWS Lambda function, and caching / rate limiting for web frameworks. Copy the connection string from the database's **Connect** → **TCP** tab.

## Signature / Usage

```shell
mkdir go-fly-upstash && cd go-fly-upstash
go mod init go-fly-upstash
go get github.com/redis/go-redis/v9
```

```go main.go
package main

import (
	"fmt"
	"log"
	"net/http"
	"os"

	"github.com/redis/go-redis/v9"
)

func main() {
	opt, err := redis.ParseURL(os.Getenv("REDIS_URL"))
	if err != nil {
		log.Fatal(err)
	}
	rdb := redis.NewClient(opt)

	http.HandleFunc("GET /{$}", func(w http.ResponseWriter, r *http.Request) {
		count, err := rdb.Incr(r.Context(), "visits").Result()
		if err != nil {
			http.Error(w, err.Error(), http.StatusInternalServerError)
			return
		}
		fmt.Fprintf(w, "Hello, visitor number %d!\n", count)
	})

	// Fly.io calls this to check the app is up and can reach Redis.
	http.HandleFunc("GET /healthz", func(w http.ResponseWriter, r *http.Request) {
		if err := rdb.Ping(r.Context()).Err(); err != nil {
			http.Error(w, err.Error(), http.StatusServiceUnavailable)
			return
		}
		fmt.Fprintln(w, "ok")
	})

	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}
	log.Printf("listening on :%s", port)
	log.Fatal(http.ListenAndServe(":"+port, nil))
}
```

```shell
REDIS_URL="rediss://default:YOUR_TOKEN@YOUR_ENDPOINT:6379" go run .
```

### AWS Lambda (`provided.al2023`)

```shell
mkdir go-lambda-upstash && cd go-lambda-upstash
go mod init go-lambda-upstash
go get github.com/redis/go-redis/v9 github.com/aws/aws-lambda-go
```

Create the client once per execution environment and keep the pool small:

```go main.go
package main

import (
	"context"
	"encoding/json"
	"log"
	"net/http"
	"os"

	"github.com/aws/aws-lambda-go/events"
	"github.com/aws/aws-lambda-go/lambda"
	"github.com/redis/go-redis/v9"
)

// Created once per execution environment and reused by every invocation it serves.
var rdb *redis.Client

func init() {
	opt, err := redis.ParseURL(os.Getenv("REDIS_URL"))
	if err != nil {
		panic(err)
	}
	// One invocation at a time per environment: a small pool is enough.
	opt.PoolSize = 2
	rdb = redis.NewClient(opt)

	// go-redis connects lazily. Ping here so the TCP and TLS handshake happens
	// during the cold start, not in the first invocation.
	if err := rdb.Ping(context.Background()).Err(); err != nil {
		log.Printf("redis ping failed: %v", err)
	}
}

func handler(ctx context.Context, req events.LambdaFunctionURLRequest) (events.LambdaFunctionURLResponse, error) {
	count, err := rdb.Incr(ctx, "counter").Result()
	if err != nil {
		return events.LambdaFunctionURLResponse{StatusCode: http.StatusInternalServerError, Body: err.Error()}, nil
	}

	body, _ := json.Marshal(map[string]int64{"count": count})
	return events.LambdaFunctionURLResponse{
		StatusCode: http.StatusOK,
		Headers:    map[string]string{"Content-Type": "application/json"},
		Body:       string(body),
	}, nil
}

func main() {
	lambda.Start(handler)
}
```

### Cache-aside helper

```go cache.go
package main

import (
	"context"
	"encoding/json"
	"errors"
	"time"

	"github.com/redis/go-redis/v9"
)

// cached returns the value stored under key, or calls load, stores its
// result for ttl and returns it.
func cached[T any](ctx context.Context, rdb *redis.Client, key string, ttl time.Duration, load func(context.Context) (T, error)) (T, error) {
	var value T

	data, err := rdb.Get(ctx, key).Bytes()
	if err == nil {
		err = json.Unmarshal(data, &value)
		return value, err
	}
	if !errors.Is(err, redis.Nil) {
		return value, err
	}

	value, err = load(ctx)
	if err != nil {
		return value, err
	}
	data, err = json.Marshal(value)
	if err != nil {
		return value, err
	}
	err = rdb.Set(ctx, key, data, ttl).Err()
	return value, err
}

type Product struct {
	ID    string  `json:"id"`
	Name  string  `json:"name"`
	Price float64 `json:"price"`
}

// loadProduct stands in for a slow database query.
func loadProduct(ctx context.Context, id string) (Product, error) {
	select {
	case <-time.After(300 * time.Millisecond):
		return Product{ID: id, Name: "Product " + id, Price: 19.99}, nil
	case <-ctx.Done():
		return Product{}, ctx.Err()
	}
}
```

### Rate limit middleware (`redis_rate`, Gin)

```shell Gin
mkdir go-redis-app && cd go-redis-app
go mod init go-redis-app
go get github.com/redis/go-redis/v9 github.com/go-redis/redis_rate/v10 github.com/gin-gonic/gin
```

```go Gin
package main

import (
	"context"
	"log"
	"net/http"
	"os"
	"strconv"
	"time"

	"github.com/gin-gonic/gin"
	"github.com/go-redis/redis_rate/v10"
	"github.com/redis/go-redis/v9"
)

func main() {
	opt, err := redis.ParseURL(os.Getenv("REDIS_URL"))
	if err != nil {
		log.Fatal(err)
	}
	rdb := redis.NewClient(opt)
	limiter := redis_rate.NewLimiter(rdb)

	r := gin.Default()
	// Gin trusts X-Forwarded-For from every client by default, which would let
	// anyone pick their own IP and skip the limit. Trust no proxy here; behind a
	// load balancer, list its addresses instead.
	if err := r.SetTrustedProxies(nil); err != nil {
		log.Fatal(err)
	}

	// Allow 10 requests per minute per client IP.
	r.Use(func(c *gin.Context) {
		res, err := limiter.Allow(c.Request.Context(), "ip:"+c.ClientIP(), redis_rate.PerMinute(10))
		if err != nil {
			c.AbortWithStatusJSON(http.StatusInternalServerError, gin.H{"error": err.Error()})
			return
		}
		c.Header("X-RateLimit-Remaining", strconv.Itoa(res.Remaining))
		if res.Allowed == 0 {
			c.Header("Retry-After", strconv.Itoa(int(res.RetryAfter.Seconds())+1))
			c.AbortWithStatusJSON(http.StatusTooManyRequests, gin.H{"error": "too many requests"})
			return
		}
		c.Next()
	})

	r.GET("/products/:id", func(c *gin.Context) {
		id := c.Param("id")
		product, err := cached(c.Request.Context(), rdb, "product:"+id, time.Minute, func(ctx context.Context) (Product, error) {
			return loadProduct(ctx, id)
		})
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": err.Error()})
			return
		}
		c.JSON(http.StatusOK, product)
	})

	log.Fatal(r.Run(":8080"))
}
```

## Options / Props

| Topic | Value |
| --- | --- |
| Connection string | `rediss://default:YOUR_TOKEN@YOUR_ENDPOINT:6379`, read from `REDIS_URL` |
| Lambda pool size | `PoolSize = 2` (one invocation at a time per environment) |
| `redis_rate.PerMinute(10)` | Burst of 10 requests, then one more every 6 seconds |

## Notes

- A `redis.Client` is a connection pool safe for concurrent use; pool tuning is on the Connect a TCP Client page
- Lambda prerequisites: Go 1.26 or newer, and the AWS SAM CLI with AWS credentials configured
- Lambda: `init` runs once per execution environment, so only the cold start pays the TCP and TLS handshake. With thousands of concurrent instances, check the plan's connection limit or use the REST API
- Lambda packaging: the `go1.x` runtime is retired; ship a binary named `bootstrap` on `provided.al2023`. The docs deploy with AWS SAM (`BuildMethod: go1.x`) and pass the connection string as a `NoEcho: true` parameter
- The docs' SAM template sets the function URL to `AuthType: NONE`, which makes it public (the template is not copied here). Use `AWS_IAM` for functions that shouldn't be public, and Secrets Manager to rotate the connection string without redeploying
- The Gin example calls `SetTrustedProxies(nil)` because Gin trusts `X-Forwarded-For` from every client by default, which lets a client pick its own IP and skip the limit. Echo and Fiber ignore forwarding headers by default. Behind a proxy, configure the framework's trusted proxies (Gin `SetTrustedProxies`, Echo `IPExtractor`, Fiber `TrustProxy`), or key on a user ID / API key
- The docs also show the same middleware for Echo v5 and Fiber v3
- Fly.io: the docs use a multi-stage Dockerfile ending in a distroless image (which has the CA certificates TLS needs) and `fly secrets set REDIS_URL=...`
- Source: https://upstash.com/docs/redis/quickstarts/go-fly (fetched 2026-12-24 from upstash/docs `1edb649b`)
- Source: https://upstash.com/docs/redis/quickstarts/go-aws-lambda (fetched 2026-12-24 from upstash/docs `1edb649b`)
- Source: https://upstash.com/docs/redis/quickstarts/go-gin-echo-fiber (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Connect a TCP Client](./connect-client.md)
- [Rust Quickstart](./quickstart-rust.md)
