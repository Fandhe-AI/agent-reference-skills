---
source: https://docs.cloud.google.com/dialogflow/cx/docs/quick/webhook
---

# Dialogflow CX Webhook Quickstart

Quickstart that adds a webhook to the shirts agent built in the "Build an agent using flows" quickstart. The webhook is hosted as a Go Cloud Function (any language supported by Cloud Functions works) and does not need code edits. It reads parameter values from the webhook request, writes a parameter value to the response, and returns a text response.

## Signature / Usage

### Cloud Function code

Create a Cloud Function in the same project as the agent (the easiest way to give Dialogflow CX secure access), set the entry point to `HandleWebhookRequest`, and use the latest Go runtime with the inline editor:

Adapted (not in the official docs): the two `log.Printf` calls that printed the whole request and response with `%+v` now print only the fulfillment tag and the number of response messages, so session parameter values are not written to the function logs.

```go
// Package cxwh contains an example Dialogflow CX webhook
package cxwh

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
)

type fulfillmentInfo struct {
	Tag string `json:"tag"`
}

type sessionInfo struct {
	Session    string         `json:"session"`
	Parameters map[string]any `json:"parameters"`
}

type text struct {
	Text []string `json:"text"`
}

type responseMessage struct {
	Text text `json:"text"`
}

type fulfillmentResponse struct {
	Messages []responseMessage `json:"messages"`
}

// webhookRequest is used to unmarshal a WebhookRequest JSON object. Note that
// not all members need to be defined--just those that you need to process.
// As an alternative, you could use the types provided by the Dialogflow protocol buffers:
// https://pkg.go.dev/google.golang.org/genproto/googleapis/cloud/dialogflow/cx/v3#WebhookRequest
type webhookRequest struct {
	FulfillmentInfo fulfillmentInfo `json:"fulfillmentInfo"`
	SessionInfo     sessionInfo     `json:"sessionInfo"`
}

// webhookResponse is used to marshal a WebhookResponse JSON object. Note that
// not all members need to be defined--just those that you need to process.
// As an alternative, you could use the types provided by the Dialogflow protocol buffers:
// https://pkg.go.dev/google.golang.org/genproto/googleapis/cloud/dialogflow/cx/v3#WebhookResponse
type webhookResponse struct {
	FulfillmentResponse fulfillmentResponse `json:"fulfillmentResponse"`
	SessionInfo         sessionInfo         `json:"sessionInfo"`
}

// confirm handles webhook calls using the "confirm" tag.
func confirm(request webhookRequest) (webhookResponse, error) {
	// Create a text message that utilizes the "size" and "color"
	// parameters provided by the end-user.
	// This text message is used in the response below.
	t := fmt.Sprintf("You can pick up your order for a %s %s shirt in 5 days.",
		request.SessionInfo.Parameters["size"],
		request.SessionInfo.Parameters["color"])

	// Create session parameters that are populated in the response.
	// The "cancel-period" parameter is referenced by the agent.
	// This example hard codes the value 2, but a real system
	// might look up this value in a database.
	p := map[string]any{"cancel-period": "2"}

	// Build and return the response.
	response := webhookResponse{
		FulfillmentResponse: fulfillmentResponse{
			Messages: []responseMessage{
				{
					Text: text{
						Text: []string{t},
					},
				},
			},
		},
		SessionInfo: sessionInfo{
			Parameters: p,
		},
	}
	return response, nil
}

// handleError handles internal errors.
func handleError(w http.ResponseWriter, err error) {
	w.WriteHeader(http.StatusInternalServerError)
	fmt.Fprintf(w, "ERROR: %v", err)
}

// HandleWebhookRequest handles WebhookRequest and sends the WebhookResponse.
func HandleWebhookRequest(w http.ResponseWriter, r *http.Request) {
	var request webhookRequest
	var response webhookResponse
	var err error

	// Read input JSON
	if err = json.NewDecoder(r.Body).Decode(&request); err != nil {
		handleError(w, err)
		return
	}
	log.Printf("Request tag: %q", request.FulfillmentInfo.Tag)

	// Get the tag from the request, and call the corresponding
	// function that handles that tag.
	// This example only has one possible tag,
	// but most agents would have many.
	switch tag := request.FulfillmentInfo.Tag; tag {
	case "confirm":
		response, err = confirm(request)
	default:
		err = fmt.Errorf("Unknown tag: %s", tag)
	}
	if err != nil {
		handleError(w, err)
		return
	}
	log.Printf("Response messages: %d", len(response.FulfillmentResponse.Messages))

	// Send response
	if err = json.NewEncoder(w).Encode(&response); err != nil {
		handleError(w, err)
		return
	}
}
```

### Agent text reference

Add the text response `You can cancel your order within $session.params.cancel-period days. Goodbye.` to the condition route of the **Order Confirmation** page (under **Agent says** in the route's **Fulfillment** section).

### Cloud Function fields (console)

- Environment: 1st gen
- Function name: shirts-agent-webhook
- Region: if you specified a region for your agent, use the same region
- HTTP Trigger type: HTTP
- URL: copy and save the value; you need it when configuring the webhook
- Authentication: Require authentication
- Require HTTPS: checked
- Runtime: the latest Go runtime; Source code: Inline Editor; Entry point: HandleWebhookRequest

### Webhook resource fields

- Display name: shirts-agent-webhook
- Webhook URL: the URL saved when creating the function
- Subtype: Standard

### Fulfillment configuration

- Page: **Order Confirmation**, Entry Fulfillment (delete the static text response first)
- Webhook: `shirts-agent-webhook` (**Enable webhook**)
- Tag: `confirm`

## Options / Props

### Simulator test: `I want to buy a large red shirt`

| Response | Explanation |
| --- | --- |
| Okay, let's start a new order. | Entry fulfillment of the **New Order** page. |
| You have selected a large, red shirt. | Condition route for form completion; also transitions to **Order Confirmation**. |
| You can pick up your order for a large red shirt in 5 days. | Entry fulfillment of **Order Confirmation** calls the webhook (`confirm` function) using request parameters. |
| You can cancel your order within 2 days. Goodbye. | Always-true condition route; uses the parameter set in the webhook response. |

## Notes

- Prerequisites: read flow basics, perform the setup steps, and complete the "Build an agent using flows" quickstart on the same agent (a shirts agent export can be downloaded and restored). Skip this guide if you do not plan to use webhooks.
- Corrected from the official docs: the source logs `log.Printf("Request: %+v", request)` and `log.Printf("Response: %+v", response)`. `%+v` prints `SessionInfo.Parameters` in full (end-user values, and any token or personal data that an agent keeps in session parameters), so the adapted code logs only the tag and the message count.
- The function is created with Authentication: Require authentication; the source says keeping the agent and the function in the same project is the easiest way for Dialogflow CX to have secure access to the function (see the webhook concept page).
- The Cloud Function is created and the webhook configured in the console; the source shows the console steps as click paths. The `confirm` tag selects the handler; most agents would have many tags.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/quick/webhook (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concept-webhook.md](./concept-webhook.md)
- [fulfillment.md](./fulfillment.md)
