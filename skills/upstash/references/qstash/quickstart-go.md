# Quickstart: Go (qstash-go)

Publish background jobs from a Go service with qstash-go, verify the `Upstash-Signature` in a `net/http` handler, create cron schedules, and test with the local dev server.

## Signature / Usage

```shell
mkdir qstash-go-app && cd qstash-go-app
go mod init qstash-go-app
go get github.com/upstash/qstash-go
```

```go main.go
package main

import (
	"crypto/subtle"
	"encoding/json"
	"io"
	"log"
	"net/http"
	"os"

	"github.com/upstash/qstash-go"
)

func main() {
	// Reads QSTASH_TOKEN (and QSTASH_URL, if set).
	client := qstash.NewClientWithEnv()
	// Reads QSTASH_CURRENT_SIGNING_KEY and QSTASH_NEXT_SIGNING_KEY. Both must be
	// set: with an empty key, a forged signature could pass the check.
	if os.Getenv("QSTASH_CURRENT_SIGNING_KEY") == "" || os.Getenv("QSTASH_NEXT_SIGNING_KEY") == "" {
		log.Fatal("QSTASH_CURRENT_SIGNING_KEY and QSTASH_NEXT_SIGNING_KEY must be set")
	}
	receiver := qstash.NewReceiverWithEnv()

	enqueueSecret := os.Getenv("ENQUEUE_SECRET")
	if enqueueSecret == "" {
		log.Fatal("ENQUEUE_SECRET must be set")
	}

	// The public address of this app, such as https://my-app.example.com.
	baseURL := os.Getenv("BASE_URL")

	// Enqueue a job: QStash calls POST /process with the body, retrying on failure.
	http.HandleFunc("POST /enqueue", func(w http.ResponseWriter, r *http.Request) {
		auth := []byte(r.Header.Get("Authorization"))
		if subtle.ConstantTimeCompare(auth, []byte("Bearer "+enqueueSecret)) != 1 {
			http.Error(w, "unauthorized", http.StatusUnauthorized)
			return
		}
		res, err := client.PublishJSON(qstash.PublishJSONOptions{
			Url:  baseURL + "/process",
			Body: map[string]any{"email": "user@example.com", "template": "welcome"},
		})
		if err != nil {
			http.Error(w, err.Error(), http.StatusInternalServerError)
			return
		}
		json.NewEncoder(w).Encode(map[string]string{"messageId": res.MessageId})
	})

	// QStash delivers the job here. Reject anything without a valid signature.
	http.HandleFunc("POST /process", func(w http.ResponseWriter, r *http.Request) {
		// The body is read before the signature is checked, so cap its size.
		body, err := io.ReadAll(http.MaxBytesReader(w, r.Body, 64<<10))
		if err != nil {
			http.Error(w, "body too large or unreadable", http.StatusRequestEntityTooLarge)
			return
		}
		err = receiver.Verify(qstash.VerifyOptions{
			Signature: r.Header.Get("Upstash-Signature"),
			Body:      string(body),
			Url:       baseURL + "/process",
		})
		if err != nil {
			http.Error(w, "invalid signature", http.StatusUnauthorized)
			return
		}

		var job struct {
			Email    string `json:"email"`
			Template string `json:"template"`
		}
		if err := json.Unmarshal(body, &job); err != nil {
			http.Error(w, err.Error(), http.StatusBadRequest)
			return
		}
		log.Printf("sending %q email to %s (message %s)", job.Template, job.Email, r.Header.Get("Upstash-Message-Id"))
		w.WriteHeader(http.StatusOK)
	})

	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}
	log.Fatal(http.ListenAndServe(":"+port, nil))
}
```

### Dev server

```shell
npx @upstash/qstash-cli dev -port=8081
```

```shell
export QSTASH_URL=... QSTASH_TOKEN=... QSTASH_CURRENT_SIGNING_KEY=... QSTASH_NEXT_SIGNING_KEY=...
export BASE_URL=http://127.0.0.1:9090 ENQUEUE_SECRET=dev-secret
PORT=9090 go run .
```

```shell
curl -X POST http://127.0.0.1:9090/enqueue -H "Authorization: Bearer dev-secret"
# {"messageId":"msg_..."}
```

### Cron schedule

Uses `fmt`, `os`, and `qstash`:

```go
baseURL := os.Getenv("BASE_URL")
if baseURL == "" {
	panic("BASE_URL must be set to the app's public address")
}
client := qstash.NewClientWithEnv()

// Call POST /process every day at 03:00 UTC.
scheduleID, err := client.Schedules().CreateJSON(qstash.ScheduleJSONOptions{
	Destination: baseURL + "/process",
	Cron:        "0 3 * * *",
	Body:        map[string]any{"email": "admin@example.com", "template": "daily-report"},
})
if err != nil {
	panic(err)
}
fmt.Println("created schedule", scheduleID)
```

## Options / Props

| Variable | Description |
| --- | --- |
| `QSTASH_TOKEN` | Read by `qstash.NewClientWithEnv()` |
| `QSTASH_URL` | Optional; without it the SDK uses the EU region, so set it for a US user |
| `QSTASH_CURRENT_SIGNING_KEY` / `QSTASH_NEXT_SIGNING_KEY` | Read by `qstash.NewReceiverWithEnv()` |
| `BASE_URL` | Public HTTPS address of the app |
| `ENQUEUE_SECRET` | App-defined secret protecting `/enqueue` (example code) |

## Notes

- Requires Go 1.22 or newer (the `"POST /enqueue"` method patterns need it)
- qstash-go is marked **experimental**: its API may change between versions
- Fail at startup when either signing key is empty: with an empty key a forged signature could pass the check
- `/process` is public, so verify before parsing, and pass the raw body bytes exactly as received. `http.MaxBytesReader` caps the body (64 KiB in the example) because it is read before verification
- A `2xx` response marks the job done; any other status or a timeout makes QStash retry
- Protect the publishing route so a public deploy doesn't let anyone spend your quota
- QStash can't reach `localhost`: use the dev server, or a local tunnel to test against the real service
- Source: https://upstash.com/docs/qstash/quickstarts/go (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [receiver.md](./receiver.md)
- [schedules.md](./schedules.md)
- [local-development.md](./local-development.md)
- [multi-region.md](./multi-region.md)
