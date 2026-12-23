---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/webhook
---

# Dialogflow CX Webhooks

Webhooks are services that host your business logic or call other services. During a session they let you use data extracted by Dialogflow CX natural language processing to generate dynamic responses, validate collected data, or trigger backend actions. A webhook is either a standard webhook (request and response fields defined by Dialogflow CX) or a flexible webhook (you define the request and response fields). The HTTP status code of the webhook call is available through the `$request.webhook_status_code` request parameter.

## Signature / Usage

### Standard webhook

When a fulfillment with a webhook is called, Dialogflow CX sends an HTTPS POST request whose body is a `WebhookRequest` JSON object (some integrations fill `WebhookRequest.payload`, for example the Phone Gateway caller ID). The service must answer with a `WebhookResponse` within the configured timeout and at most 64 KiB. Reference: `WebhookRequest` / `WebhookResponse` in REST v3 and v3beta1.

### Flexible webhook request

Session parameter values are sent with parameter references. In the URL no URL-escaping or quotes are needed (a list or composite value is provided as JSON):

```text
https://your-webhook-service.com/handler?f=$session.params.fruit&s=$session.params.size
```

In the JSON body (available when the method is `POST`, `PUT` or `PATCH`), wrap the reference in quotation marks regardless of the parameter type:

```json
{
  "fruitParameter": "$session.params.fruit",
  "sizeParameter": "$session.params.size"
}
```

### Flexible webhook response

Specify a scalar, list or composite field with this format:

```text
$.fully.qualified.path.to.field
```

For the following response:

```json
{
  "routes" : [
    {
      "legs" : [
        {
          "distance" : {
            "text" : "2,064 mi",
            "value" : 3321004
          }
        }
      ]
    }
  ]
}
```

the "value" field is addressed with:

```text
$.routes[0].legs[0].distance.value
```

### Service Agent address and setup

The Dialogflow CX Service Agent service account has the address:

```text
service-PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com
```

If your agent was created before November 01, 2020, create a new agent for the project and then trigger creation of the service account:

```bash
gcloud beta services identity create --service=dialogflow.googleapis.com --project=PROJECT_ID
```

### Roles and permissions

- Cloud Run (service agent ID token): grant the Cloud Run Invoker role (`roles/run.invoker`) to the Dialogflow CX Service Agent `service-PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com`. If the webhook function is in a different project than the agent, grant the Cloud Run Invoker or Cloud Functions Invoker (`roles/cloudfunctions.invoker`) role to the Dialogflow CX Service Agent in the Cloud Run resource project.
- Service account authentication: configuring the webhook requires `roles/iam.serviceAccountUser`; to generate tokens the Dialogflow Service Agent needs `roles/iam.serviceAccountTokenCreator`. The service account must also have permissions to access the service that hosts the webhook.
- Secret Manager: grant the Dialogflow Service Agent the Secret Manager Secret Accessor role (`roles/secretmanager.secretAccessor`) on the secret.
- Service Directory: grant `servicedirectory.viewer` (`roles/servicedirectory.viewer`) and `servicedirectory.pscAuthorizedService` (`roles/servicedirectory.pscAuthorizedService`) to the Dialogflow CX Service Agent in the project where Service Directory is located; if that is a different project than the agent's, also grant `servicedirectory.viewer` in the agent project.

### Webhook errors

- Status codes your webhook code should return on error: `400`, `401`, `403`, `404`, `500`, `503`.
- Error situations: timeout exceeded, error status code, invalid response, service unavailable. Dialogflow CX invokes a webhook error or timeout built-in event and continues processing.
- Automatic retries: at most one retry, only when the initial attempt fails with an eligible transient error (such as HTTP `5xx`, `429`, a dropped or reset connection, an unreachable host, a connection or DNS timeout, or a transient failure in outbound request infrastructure) and at least 1 second remains in the configured webhook timeout. HTTP `4xx` errors other than `429` are not retried. Automatic retries are enabled by default and cannot be disabled.

## Options / Props

### Resource settings (standard webhook)

| X | Item |
|---|---|
| Display name | The name shown in the console for the webhook. |
| Webhook timeout | When Dialogflow CX sends an HTTP request to your webhook service, this setting controls the total timeout in seconds for the webhook call (shared across the initial attempt and any retry), not the overall conversational turn. If the first attempt fails with an eligible transient error while at least 1 second remains, Dialogflow CX retries once within the remaining timeout; if the request times out or less than 1 second remains, it fails without retrying. When a timeout occurs, Dialogflow CX invokes a webhook.error.timeout event. For details, see Automatic retries. |
| Type | Set to Service directory if you are using service directory for private network access, otherwise set to Generic web service. |
| Webhook URL | Provide the URL address for your webhook service. |
| Subtype | Set to *Standard*. |
| Environment-specific webhook | You can provide environment-specific webhooks. |
| Authentication | See the Authentication section. |
| Custom CA certificate | This is used to upload custom CA certificates. |

### Resource settings (flexible webhook)

| X | Item |
|---|---|
| Display name | The name shown in the console for the webhook. |
| Webhook timeout | When Dialogflow CX sends an HTTP request to your webhook service, this setting controls the total timeout in seconds for the webhook call (shared across the initial attempt and any retry), not the overall conversational turn. If the first attempt fails with an eligible transient error while at least 1 second remains, Dialogflow CX retries once within the remaining timeout; if the request times out or less than 1 second remains, it fails without retrying. When a timeout occurs, Dialogflow CX invokes a webhook.error.timeout event. For details, see Automatic retries. |
| Type | Set to Service directory if you are using service directory for private network access, otherwise set to Generic web service. |
| Webhook URL | Provide the URL address for your webhook service, which may include references to session parameters. |
| Subtype | Set to *Flexible*. |
| Method | Set the HTTP method for the webhook request. |
| Request body | Provide the request JSON body as described above. |
| Response configuration | Provide the session parameters that should be set to response fields as described above. |
| Environment-specific webhook | You can provide environment-specific webhooks |
| Authentication | See the authentication section. |
| Custom CA certificate | This is used to upload custom CA certificates. |

### Authentication mechanisms

| X | Item |
|---|---|
| Authentication headers | Optional HTTP header key-value pairs added to requests (commonly `authorization`). Values support session parameter references and system function parsing. A static credential should be supplied through Secret Manager. |
| Basic auth with username and password | Username and password; adds `"authorization: Basic <base 64 encoding of the string username:password>"`. Secret Manager recommended. |
| Third-party OAuth | Client credential flow only (RFC 6749 section 4.4). Secret Manager recommended for the client secret. |
| Service agent access tokens | Discontinued. |
| Service account | Access token from a service account; can be used to access other Google Cloud APIs. |
| Service agent ID tokens | ID token from the Dialogflow CX service agent; accesses Cloud Run resources. |
| Mutual TLS authentication | See the Mutual TLS authentication documentation. |

### Third-party OAuth settings

| X | Item |
|---|---|
| Client ID | Client ID used when requesting an OAuth token. |
| Client Secret | Secret used when requesting an OAuth token. |
| OAuth Endpoint URL | URL used to request an OAuth token. |
| OAuth Scopes | Comma-separated list of scopes. |

## Notes

- Requirements: HTTPS only (HTTP is unsupported); the URL must be publicly accessible unless hosted as a Cloud Run resource or reached as a Service Directory webhook.
- VPC Service Controls: the requirements list on this page says "If your agent does not integrate with Service Directory private network access, webhook calls are outside the service perimeter and are blocked when enabling VPC Service Controls." The VPC Service Controls page lists two supported webhook types inside a perimeter: "Webhooks can be used to directly connect to a Cloud Function or Cloud Run endpoint within the same service perimeter as the Agent" and "Webhooks can be used to connect to services integrated with Service Directory private network access", followed by "Any other type of webhook service is not supported and will be blocked." (https://docs.cloud.google.com/dialogflow/cx/docs/concept/vpc-service-controls, retrieved 2026-11-28). Under a perimeter, a Cloud Function or Cloud Run endpoint in the same perimeter as the agent can be called directly; any other webhook service must be reached through Service Directory private network access. See also the Cloud Run note below.
- Webhook timeout: the initial attempt and any retry share the single configured timeout, so a single webhook call does not exceed it. With a 5-second timeout, an HTTP `503` after 1.5 seconds is retried with the remaining 3.5 seconds; an HTTP `504` after 4.5 seconds, or no response within 5 seconds, is not retried and the applicable error handler (`webhook.error.unavailable`, `webhook.error.timeout` or `webhook.error`) runs. For strict upstream limits (for example IVR with a 10-second turn limit), budget each call directly against its timeout; several webhooks in one turn run sequentially, so keep each timeout low enough. Make the service idempotent or deduplicate requests; for long operations return an immediate `200 OK` with a fallback message and process asynchronously.
- If multiple authentication options are enabled, the priority is: Authentication headers, Basic auth, Third-party OAuth, Service agent auth.
- IP ranges are not recommended for authenticating webhook requests. If you must, allow ranges from `https://www.gstatic.com/ipranges/goog.json` and deny those from `https://www.gstatic.com/ipranges/cloud.json`; Dialogflow cannot guarantee IP ranges for machines that send webhook requests.
- After Dec 14, 2026, exported agents no longer contain raw value credentials for authentication headers, basic auth with username and password, or third-party OAuth.
- Exports (release notes, December 14, 2026): raw value API keys, OAuth client secrets, bearer tokens, username/password and static HTTP `Authorization` headers are no longer included when exporting agents, flows, playbooks or tools. Migrate to Secret Manager authentication, and if earlier exports contain raw credentials, review them and rotate the exposed credentials.
- Secret Manager permission check (release notes, December 14, 2026): `Webhooks.CreateWebhook` / `UpdateWebhook` and `Environments.CreateEnvironment` / `UpdateEnvironment` that add or re-target Secret Manager references, and `Agents.UpdateAgent` that adds or modifies an mTLS custom client certificate, verify that the caller holds `secretmanager.versions.access` on the referenced secret versions. Requests fail if the caller lacks access (`PERMISSION_DENIED`) or if one request adds or re-targets more than 100 secret versions. Existing webhooks, environments and agents whose Secret Manager references, destinations and client certificates don't change are unaffected by unrelated updates.
- Endpoint updates (release notes, December 2, 2026): changing the endpoint with `Webhooks.UpdateWebhook`, `Tools.UpdateTool` or `Environments.UpdateEnvironment` requires re-supplying or clearing stored inline credentials instead of keeping `"REDACTED"` values.
- Import and restore (release notes, December 2, 2026): `ImportAgent`, `RestoreAgent`, `ImportFlow`, `ImportTools`, `ImportPlaybook`, `RestoreToolVersion` and full-replacement `Tools.UpdateTool` calls with an empty update mask reject new Dialogflow Service Agent access-token authentication configurations. Existing resources that already use it and `Backups.RestoreBackup` are unaffected. `ImportAgent`, `RestoreAgent` and `ImportFlow` register webhook mTLS client certificates under the destination webhook and require valid certificate and key data with Secret Manager read access for the destination project's Dialogflow Service Agent; importing or restoring with `FALLBACK` conflict options clears existing webhook client certificates.
- Invoker permission checks (release notes, December 2, 2026): `Webhooks.UpdateWebhook` enforces Cloud Run and Cloud Functions invoker IAM permission checks for Service Directory URIs and flexible webhook host templates targeting `run.app` or `cloudfunctions.net` subdomains; runtime VPC Service Controls egress waivers apply only to `https` URLs matching those exact subdomains.
- Third-party OAuth: the token request is a POST with `Content-Type: application/x-www-form-urlencoded` and `grant_type=client_credentials`, `client_id`, `client_secret` and a space-separated `scope` in the body (no Basic `Authorization` header); custom webhook headers are not sent to the OAuth endpoint (use the endpoint URL query string). Tokens are reused per client ID, endpoint URL and scopes within the same agent and server, but servers do not share caches, so consider an API proxy.
- Service agent ID token: the audience is the entire webhook URL without query parameters; it must be supported by the Cloud Run custom audiences. For `cloudfunctions.net` URLs, additional path elements fail authorization by default, and Cloud Run functions (1st gen) does not support custom audiences. For Cloud Run behind a load balancer, add the load balancer URL as a custom audience. Webhooks can validate the token with Google client libraries.
- Service account across projects requires an organization policy that supports it; both permissions are granted in the project containing the service account.
- Secret Manager: only global secrets are supported (not regional). Secret value format is `Bearer <YOUR_CREDENTIAL>` for headers and `<YOUR_USERNAME>:<YOUR_PASSWORD>` for basic auth, without a trailing newline; secret version name format is `projects/PROJECT_ID/secrets/SECRET_ID/versions/VERSION_ID`.
- Cloud Run: if you authenticate with URL-based username and password or HTTP headers, you must allow unauthenticated access to the Cloud Run resource; Service Agent Auth with an ID token is the secure option. Cloud Run outside the VPC Service Controls perimeter of the agent project is not supported; internal-only Cloud Run in the same project or perimeter can be used.
- Service Directory: Dialogflow CX caches Service Directory information for 90 seconds. A private uptime check can help troubleshoot. For Go containerized webhooks see the Go ezcx framework (`github.com/googleCloudPlatform/ezcx`).
- Default trust store verification applies for HTTPS certificates; use custom CA certificates for self-signed or custom roots.
- API: create with the `create` method of `Webhook`, edit with `patch` / `update` (environment-specific settings through `Environment` `patch` / `update`); Service Directory uses the `serviceDirectory` field. The source also shows console steps and client library tables.
- Delete or change webhooks only in a disposable project first; secret and IAM changes affect other users of the project. Distance: Secret Manager and VPC Service Controls are covered by `gcp-security`, service accounts and IAM by `gcp-foundation`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/webhook (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/vpc-service-controls (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 2 and 14, 2026; retrieved 2026-12-24)

## Related

- [quick-webhook.md](./quick-webhook.md)
- [fulfillment.md](./fulfillment.md)
- [parameter.md](./parameter.md)
