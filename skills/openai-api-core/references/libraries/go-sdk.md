# Go SDK

OpenAI API helper for Go, currently in beta. Import path `github.com/openai/openai-go/v3`.

## Signature / Usage

```go
import (
	"github.com/openai/openai-go/v3" // imported as openai
)
```

```go
package main

import (
	"context"
	"fmt"

	"github.com/openai/openai-go/v3"
	"github.com/openai/openai-go/v3/responses"
)

func main() {
	client := openai.NewClient()

	resp, err := client.Responses.New(context.TODO(), responses.ResponseNewParams{
		Model: "gpt-6.2-astra",
		Input: responses.ResponseNewParamsInputUnion{OfString: openai.String("Say this is a test")},
	})
	if err != nil {
		panic(err.Error())
	}

	fmt.Println(resp.OutputText())
}
```

## Notes

- `openai.NewClient()` reads `OPENAI_API_KEY` from the environment by default.
- Request bodies use typed param unions (e.g. `ResponseNewParamsInputUnion`) rather than plain strings/maps.
- Source inconsistency: the changelog (2026-12-02) announces Go SDK 4.0 (base64-encoded embeddings, improved request serialization, stronger authentication and webhook verification, removal of retired APIs), but the official SDK page (https://developers.openai.com/api/docs/libraries, retrieved 2026-12-10) still shows the `github.com/openai/openai-go/v3` import path. The Go module proxy (`proxy.golang.org/github.com/openai/openai-go/v4/@latest`, retrieved 2026-12-10) serves `v4.4.0`, so v4 code uses the `/v4` import path; the `/v3` path above is the documented one. The v4 import path was not compile-checked here.
- Source: [github.com/openai/openai-go](https://github.com/openai/openai-go).

## Related

- [Java SDK](./java-sdk.md)
- [Ruby SDK](./ruby-sdk.md)
