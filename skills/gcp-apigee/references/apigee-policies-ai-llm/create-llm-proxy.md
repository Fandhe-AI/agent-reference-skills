---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/create-llm-proxy
---

# Create an LLM API proxy

Create the proxy from the **LLM** template in the wizard, or author a bundle and import it with the Apigee API, and format gateway-generated responses with `<LLMResponse>`.

## Signature / Usage

Prerequisites: an Apigee environment. For Gemini and Claude: enable the Agent Platform API (`aiplatform.googleapis.com`) and the model in Model Garden, create a deployment service account with `roles/aiplatform.user`, and grant the deploying user `roles/iam.serviceAccountUser` on it. For OpenAI: an API key, given in the wizard (stored in a new encrypted KVM) or in an encrypted KVM with an `api-key` entry.

Wizard: **Proxy development > API proxies > Create**, **LLM** template, select provider and model, set outbound authentication, enter name and base path, then optionally deploy (Gemini and Claude need a service account). Skip the Deploy step until a caller authentication policy is attached to the proxy (see Notes).

### Bundle

```xml
<!-- apiproxy/my-llm-api.xml -->
<APIProxy name="my-llm-api">
  <ProxyOperationMode>LLM</ProxyOperationMode>
  <Description>My LLM proxy.</Description>
</APIProxy>
```

Gemini (Agent Platform OpenAI-compatible endpoint; put the model, for example `google/gemini-2.5-flash`, in the request body):

Adapted (not in the official docs): the official Gemini target has no `<Authentication>` element; `<GoogleAccessToken>` is added so that the hand-authored bundle sends the deployment service account's token.

```xml
<!-- apiproxy/targets/default.xml -->
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <Authentication>
      <GoogleAccessToken>
        <Scopes>
          <Scope>https://www.googleapis.com/auth/cloud-platform</Scope>
        </Scopes>
      </GoogleAccessToken>
    </Authentication>
    <URL>https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions</URL>
  </HTTPTargetConnection>
</TargetEndpoint>
```

Claude (native Agent Platform endpoint):

Adapted (not in the official docs): the official Claude target has no `<Authentication>` element; `<GoogleAccessToken>` is added so that the hand-authored bundle sends the deployment service account's token.

```xml
<!-- apiproxy/targets/default.xml -->
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <Authentication>
      <GoogleAccessToken>
        <Scopes>
          <Scope>https://www.googleapis.com/auth/cloud-platform</Scope>
        </Scopes>
      </GoogleAccessToken>
    </Authentication>
    <URL>https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/claude-opus-4:rawPredict</URL>
  </HTTPTargetConnection>
</TargetEndpoint>
```

OpenAI:

```xml
<!-- apiproxy/targets/default.xml -->
<TargetEndpoint name="default">
  <HTTPTargetConnection>
    <URL>https://api.openai.com/v1/chat/completions</URL>
  </HTTPTargetConnection>
</TargetEndpoint>
```

Create the encrypted KVM for the OpenAI key:

```bash
# Create an encrypted, environment-scoped KVM.
curl -X POST \
  "https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/keyvaluemaps" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{"name": "my-llm-api-openai-credentials", "encrypted": true}'

# Add the OpenAI API key in the api-key entry.
curl -X POST \
  "https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/keyvaluemaps/my-llm-api-openai-credentials/entries" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{"name": "api-key", "value": "OPENAI_API_KEY"}'
```

### Caller authentication (before deploying)

Adapted (not in the official docs): the official bundle does not authenticate callers; a VerifyAPIKey policy, an AssignMessage policy that removes the caller's `x-api-key` header so that it is not forwarded to the provider, and a ProxyEndpoint that attaches both to the request PreFlow are added.

```xml
<!-- apiproxy/policies/VA-VerifyAPIKey.xml -->
<VerifyAPIKey name="VA-VerifyAPIKey">
  <APIKey ref="request.header.x-api-key"/>
</VerifyAPIKey>
```

```xml
<!-- apiproxy/policies/AM-RemoveApiKey.xml -->
<AssignMessage name="AM-RemoveApiKey">
  <AssignTo createNew="false" transport="http" type="request"/>
  <Remove>
    <Headers>
      <Header name="x-api-key"/>
    </Headers>
  </Remove>
</AssignMessage>
```

```xml
<!-- apiproxy/proxies/default.xml -->
<ProxyEndpoint name="default">
  <PreFlow name="PreFlow">
    <Request>
      <Step><Name>VA-VerifyAPIKey</Name></Step>
      <Step><Name>AM-RemoveApiKey</Name></Step>
    </Request>
  </PreFlow>
  <HTTPProxyConnection>
    <BasePath>/BASE_PATH</BasePath>
  </HTTPProxyConnection>
  <RouteRule name="default">
    <TargetEndpoint>default</TargetEndpoint>
  </RouteRule>
</ProxyEndpoint>
```

To get `API_KEY`, create an API product that includes the proxy, register a developer and a developer app with that product, and use the app's key (see [configure-proxy-with-yaml-example.md](../apigee-yaml-proxy-ai-gateway/configure-proxy-with-yaml-example.md)).

### Import and deploy

Replace `ORG`, `ENV` and `SA_EMAIL`. Zip the `apiproxy` directory, then import:

```bash
curl -X POST \
  "https://apigee.googleapis.com/v1/organizations/ORG/apis?name=my-llm-api&action=import" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -F "file=@my-llm-api.zip"
```

Deploy only a revision that has caller authentication attached (omit `serviceAccount` for OpenAI proxies):

```bash
curl -X POST \
  "https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/apis/my-llm-api/revisions/1/deployments?serviceAccount=SA_EMAIL" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### Test request

Adapted (not in the official docs): an `x-api-key` header is added to the OpenAI test request for the VerifyAPIKey policy added above.

```bash
curl -X POST "https://apigee.example.com/BASE_PATH" \
  -H "Content-Type: application/json" \
  -H "x-api-key: API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

### Custom message with LLMResponse

`<Message>` holds plain text; `<Reason>` is reported in `X-Apigee-LLM-Intercept-Reason`.

```xml
<AssignMessage name="AM-quota-friendly">
  <AssignTo createNew="false" transport="http" type="response"/>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <LLMResponse>
    <Message>You've hit your daily request limit. Try again later, or upgrade your plan for more capacity.</Message>
    <FinishReason>stop</FinishReason>
    <Reason>quota_friendly</Reason>
  </LLMResponse>
</AssignMessage>
```

Return it when a policy raises a fault:

```xml
<FaultRules>
  <FaultRule name="quota-fault">
    <Condition>fault.name = "QuotaViolation"</Condition>
    <Step><Name>AM-quota-friendly</Name></Step>
  </FaultRule>
</FaultRules>
```

For an OpenAI target (and a Gemini proxy on the OpenAI-compatible endpoint) the result is:

```text
HTTP/1.1 200 OK
Content-Type: application/json
X-Apigee-LLM-Intercept-Reason: quota_friendly
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "created": 1752480000,
  "model": "gpt-4o",
  "choices": [{
    "index": 0,
    "message": {"role": "assistant", "content": "You've hit your daily request limit. Try again later, or upgrade your plan for more capacity."},
    "finish_reason": "stop"
  }]
}
```

Set `<StatusCode>` to `400` or higher to return the provider's error envelope:

```xml
<AssignMessage name="AM-safety-block">
  <AssignTo createNew="false" transport="http" type="response"/>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <LLMResponse>
    <Message>This request violates our safety policy.</Message>
    <Reason>safety_block</Reason>
    <StatusCode>451</StatusCode>
  </LLMResponse>
</AssignMessage>
```

## Options / Props

### `FinishReason` mapping

| `<FinishReason>` | Gemini `finishReason` | OpenAI `finish_reason` | Anthropic `stop_reason` |
|---|---|---|---|
| `stop` (default) | `STOP` | `stop` | `end_turn` |
| `max_tokens` | `MAX_TOKENS` | `length` | `max_tokens` |
| `safety` | `SAFETY` | `content_filter` | `end_turn` |
| `tool_call` | `OTHER` | `tool_calls` | `tool_use` |
| `other` | `OTHER` | `stop` | `end_turn` |

## Notes

- **Add caller authentication.** The official bundle examples do not authenticate the caller, so anyone who can reach the proxy can send billable requests. Attach a VerifyAPIKey (or OAuthV2) policy to the request PreFlow before deploying; do not deploy a wizard-created proxy before the policy is attached.
- Adapted from the official docs: the `<Authentication>` element in the Gemini and Claude targets, the VerifyAPIKey and AssignMessage (header removal) policies, the ProxyEndpoint PreFlow and the `x-api-key` header in the OpenAI test request are not in the source. Send the same header in Gemini and Claude requests.
- Outbound authentication for Gemini and Claude: the source says to configure it, but its target XML shows only `<URL>`. The added `<Authentication>` element follows the Google authentication overview, which lists TargetEndpoint as a supported context (https://docs.cloud.google.com/apigee/docs/api-platform/security/google-auth/overview, retrieved 2026-12-23); the `cloud-platform` scope follows the TargetEndpoint `<GoogleAccessToken>` sample in the API proxy configuration reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference, retrieved 2026-12-23). Deploy with a service account.
- The source says the OpenAI proxy reads the key from the KVM but shows no policy that does so. A hand-authored bundle needs its own policies for this (for example KeyValueMapOperations to read `api-key` and AssignMessage to set the outbound `Authorization` header).
- Do not leave a real OpenAI key in shell history: the `OPENAI_API_KEY` in the KVM command is a placeholder.
- Set `defaultFormat` on `<ProxyOperationMode>` so that request-path faults (Quota, VerifyAPIKey, OAuth, SpikeArrest) use the provider's format.
- `<LLMResponse>` cannot be written inline in RaiseFault; put it in a named AssignMessage policy and reference that from a `<FaultRule>` or from RaiseFault.
- `<ProxyOperationMode>` is stored per revision; an unsupported value returns HTTP `400` and creates no revision. `gcloud` and Terraform need no new flag because the element travels in the bundle XML.
- Version requirement: the release notes entry "LLM API proxies" of December 3, 2026 says "Available in Apigee `1-18-0-apigee-11` and later" and "generally available to all Apigee X customers". Neither that entry nor the source page states support for Apigee hybrid (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/create-llm-proxy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [llm-proxies-overview.md](./llm-proxies-overview.md)
- [llm-token-quota-policy.md](./llm-token-quota-policy.md)
