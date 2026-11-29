---
source: https://docs.cloud.google.com/dialogflow/es/docs/fulfillment-webhook
---

# Dialogflow ES Fulfillment Webhook

To use fulfillment in production you must implement and deploy a webhook service that accepts JSON `WebhookRequest` POST requests and returns JSON `WebhookResponse` bodies. This page covers service requirements, authentication, request / response formats and limits, enabling fulfillment, error handling, Cloud Run functions, and service identity tokens.

## Signature / Usage

### Webhook request

Dialogflow sends an HTTPS POST with a JSON body when an intent configured for fulfillment is matched. Integration-specific end-user information is available in `originalDetectIntentRequest`.

```json
{
  "responseId": "response-id",
  "session": "projects/project-id/agent/sessions/session-id",
  "queryResult": {
    "queryText": "End-user expression",
    "parameters": {
      "param-name": "param-value"
    },
    "allRequiredParamsPresent": true,
    "fulfillmentText": "Response configured for matched intent",
    "fulfillmentMessages": [
      {
        "text": {
          "text": [
            "Response configured for matched intent"
          ]
        }
      }
    ],
    "outputContexts": [
      {
        "name": "projects/project-id/agent/sessions/session-id/contexts/context-name",
        "lifespanCount": 5,
        "parameters": {
          "param-name": "param-value"
        }
      }
    ],
    "intent": {
      "name": "projects/project-id/agent/intents/intent-id",
      "displayName": "matched-intent-name"
    },
    "intentDetectionConfidence": 1,
    "diagnosticInfo": {},
    "languageCode": "en"
  },
  "originalDetectIntentRequest": {}
}
```

### Text response

```json
{
  "fulfillmentMessages": [
    {
      "text": {
        "text": [
          "Text response from webhook"
        ]
      }
    }
  ]
}
```

### Follow-up event

```json
{
  "followupEventInput": {
    "name": "event-name",
    "languageCode": "en-US",
    "parameters": {
      "param-name": "param-value"
    }
  }
}
```

### Custom payload

Adapted (not in the official docs): removed the `//` comments and the trailing comma, which are not valid JSON.

```json
{
  "fulfillmentMessages": [
    {
      "payload": {
        "facebook": {
          "attachment": {
            "type": "",
            "payload": {}
          }
        },
        "slack": {
          "text": "",
          "attachments": []
        },
        "richContent": [
          [
            {
              "type": "image",
              "rawUrl": "https://example.com/images/logo.png",
              "accessibilityText": "Example logo"
            }
          ]
        ]
      }
    }
  ]
}
```

### Webhook error in the detect intent response

Adapted (not in the official docs): the source's top-level `status` field is replaced with the v2 `webhookStatus` field, and its `206` code with a placeholder.

```text
"webhookStatus": {
    "code": <google.rpc.Code value>,
    "message": "Webhook call failed. <details of the error...>"
}
```

### Create the Dialogflow Service Agent (agents created before May 10, 2021)

```bash
gcloud beta services identity create --service=dialogflow.googleapis.com --project=agent-project-id
```

### Sample webhook (Python, Cloud Run functions)

```python
# TODO: change the default Entry Point text to handleWebhook
import functions_framework


@functions_framework.http
def handleWebhook(request):
    req = request.get_json()

    responseText = ""
    intent = req["queryResult"]["intent"]["displayName"]

    if intent == "Default Welcome Intent":
        responseText = "Hello from a GCF Webhook"
    elif intent == "get-agent-name":
        responseText = "My name is Flowhook"
    else:
        responseText = f"There are no fulfillment responses defined for Intent {intent}"

    # You can also use the google.cloud.dialogflowcx_v3.types.WebhookRequest protos instead of manually writing the json object
    res = {"fulfillmentMessages": [{"text": {"text": [responseText]}}]}

    return res
```

## Notes

- Webhook service requirements: handle HTTPS requests (HTTP is not supported); the webhook service URL must be publicly accessible; handle POST requests with a JSON `WebhookRequest` body; respond with a JSON `WebhookResponse` body.
- Authentication, login username and password: optional webhook settings; if supplied, Dialogflow adds an authorization HTTP header of the form `"authorization: Basic <base 64 encoding of the string username:password>"`.
- Authentication headers: optional HTTP header key-value pairs in the webhook settings, added to webhook requests; it is common to provide a single pair with a key of `authorization`.
- Cloud Run functions built-in authentication: don't supply username, password, or authorization headers; if you supply any of these fields, they won't be used for the built-in authentication.
- Service identity tokens: if you don't supply login username, login password, or a header with a key of `authorization`, Dialogflow assumes service identity tokens and adds a header of the form `"authorization: Bearer <identity token>"`.
- Mutual TLS authentication: see https://docs.cloud.google.com/dialogflow/es/docs/fulfillment-mtls.
- Webhook response contents: the response Dialogflow returns to the end-user (`fulfillmentMessages`), updates to contexts active for the conversation (`outputContexts`), a follow-up event to trigger an intent match (`followupEventInput`), and a custom payload sent to the integration or detect intent client.
- Response limits: the source says to respond within 10 seconds for Google Assistant applications (an integration that has since been removed, see the Deprecated line below) or 5 seconds for other applications, otherwise the request times out; keep the response size to 64 KiB or less.
- Error status codes the webhook should return: `400` Bad request, `401` Unauthorized, `403` Forbidden, `404` Not found, `500` Internal server error, `503` Service unavailable.
- API: the agent `getFulfillment` and `updateFulfillment` methods manage fulfillment settings; to enable fulfillment for an intent, set the intent `webhookState` field to `WEBHOOK_STATE_ENABLED`.
- Webhook source IPs are in the subset of those listed at https://www.gstatic.com/ipranges/goog.json that exclude those at https://www.gstatic.com/ipranges/cloud.json. Beyond this, Dialogflow can't make any guarantees about IP ranges; instead of restricting access by IP range, use one of the authentication methods above.
- It's important to secure your webhook service so that only you or your Dialogflow agent are authorized to make requests. The Python sample above performs no authentication by itself; the source relies on the authentication methods listed above.
- Enable fulfillment in the Dialogflow ES console: select an agent, **Fulfillment** in the sidebar, toggle **Webhook** to **Enabled**, fill in the form (leave authentication blank if not needed), **Save**. For an intent: **Intents**, select the intent, **Fulfillment** section, toggle **Enable webhook call for this intent**, **Save**.
- In any of these error situations Dialogflow responds with the built-in response configured for the matched intent: the response timeout was exceeded, an error status code was received, the response is invalid, or the webhook service is unavailable.
- If a detect intent API call triggers the match, the `webhookStatus` field of the detect intent response contains the webhook error information. `webhookStatus` is a `google.rpc.Status` object (`code`, `message`, `details`); its `code` is not an HTTP status code: googleapis-common-protos 1.76.0 `google/rpc/status.proto` describes it in a comment as `The status code, which should be an enum value of [google.rpc.Code][google.rpc.Code].`
- Corrected from the official docs: the source says "the `status` field in the detect intent response contains the webhook error information" and shows `"status": { "code": 206, "message": "Webhook call failed. <details of the error...>" }`. In the local `dialogflow.v2.json` and `dialogflow.v2beta1.json` Discovery documents `GoogleCloudDialogflowV2DetectIntentResponse` has the properties `outputAudio`, `outputAudioConfig`, `queryResult`, `responseId` and `webhookStatus` (`GoogleCloudDialogflowV2beta1DetectIntentResponse` adds `alternativeQueryResults`), `webhookStatus` is a `GoogleRpcStatus` (`code` int32, `message`, `details`), and neither the response nor `QueryResult` has a `status` field. `206` is not one of the `google.rpc.Code` values (0 to 16) in googleapis-common-protos 1.76.0 `google/rpc/code.proto`, so the example uses a placeholder.
- Automatic retries: Dialogflow ES retries on certain webhook errors; only non-terminal errors, such as timeout or connection errors, are retried. To reduce duplicated calls, set longer webhook timeout thresholds and support idempotency or deduplicate requests.
- Cloud Run functions: the inline editor integrates with Cloud Run functions. A function in the same project as the agent can be called without extra configuration. Manual setup is needed when (1) the **Dialogflow Service Agent** service account `service-agent-project-number@gcp-sa-dialogflow.iam.gserviceaccount.com` does not exist for the agent project (it is normally created with the first agent; agents created before May 10, 2021 may need to create a new agent and run the `gcloud beta services identity create` command above), or (2) the function is in a different project than the agent, in which case provide the **Cloud Functions Invoker** IAM role (`roles/cloudfunctions.invoker`) to the Dialogflow Service Agent service account in the function's project.
- Service identity tokens: Dialogflow provides a Google identity token with each request. A webhook can optionally validate it with Google client libraries or open-source libraries such as github.com/googleapis/google-auth-library-nodejs, for example by verifying that the `email` of the ID token is `service-agent-project-number@gcp-sa-dialogflow.iam.gserviceaccount.com`.
- Corrected from the official docs: the custom payload example contained `// for Facebook Messenger integration`, `// for Slack integration`, `// for Dialogflow Messenger integration` and `// custom integration payload here` comments plus a trailing comma after the `richContent` array (`],` before the last comment); these were removed to make valid JSON.
- Omitted: the source also shows output context, card, Google Assistant and session entity response examples, and Go, Java and Node.js webhook samples (the Node.js sample uses snake_case `fulfillment_messages`).
- Deprecated: the Dialogflow ES Google Assistant integration page says "Google Assistant Conversational Actions was sunsetted on June 13, 2023. At that time, this Dialogflow Google Assistant integration was removed." Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/aog (retrieved 2026-11-28). The Google Assistant / Actions on Google mentions on this page describe that removed integration and are historical.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/fulfillment-webhook (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- This page covers Dialogflow ES webhooks; Dialogflow CX is covered by the CX categories of this skill. The Python sample's comment, as written in the source, mentions `google.cloud.dialogflowcx_v3` protos.

## Related

- [fulfillment-overview.md](./fulfillment-overview.md)
- [api-overview.md](./api-overview.md)
