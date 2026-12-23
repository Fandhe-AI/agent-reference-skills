---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-llm-response-policy
---

# SanitizeModelResponse policy

The SanitizeModelResponse policy uses Model Armor to evaluate responses from generative AI models for harmful or offensive content, protecting AI clients. It is used together with the SanitizeUserPrompt policy. This is an Extensible policy (cost or utilization implications depend on your Apigee license). The page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. Supported on Apigee and on Apigee hybrid version 1.15.1 and later.

## Signature / Usage

Before use: create a Model Armor template, set the API endpoint for the Model Armor service, and enable the Model Armor APIs. The service account used to deploy Apigee proxies needs `roles/modelarmor.user` and `roles/modelarmor.viewer`.

### Syntax

```xml
<SanitizeModelResponse async="false" continueOnError="false" enabled="true" name="sanitize-response">
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <DisplayName>sanitize-response-sample</DisplayName>
  <ModelArmor>
    <TemplateName>projects/{project}/locations/{location}/templates/{template-name}</TemplateName>
  </ModelArmor>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content)}</UserPromptSource>
  <LLMResponseSource>{jsonPath('$.candidates[-1].content.parts',response.content)}</LLMResponseSource>
  <FunctionCallSource>{jsonPath('$.candidates[-1].content.parts[-1].functionCall.args',response.content)}</FunctionCallSource>
  <ContinuousScan>false</ContinuousScan>
</SanitizeModelResponse>
```

### Template name from flow variables

```xml
<ModelArmor>
  <TemplateName>projects/{organization.name}/locations/{system.region.name}/templates/{id}</TemplateName>
</ModelArmor>
```

### Continuous scan of an SSE stream

Set `<ContinuousScan>true</ContinuousScan>` and point `<LLMResponseSource>` at `response.event.current.data`. The policy runs in an SSE `EventFlow`.

```xml
<SanitizeModelResponse async="false" continueOnError="false"
    enabled="true" name="SMR-ContinuousScan">
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <DisplayName>SMR-ContinuousScan</DisplayName>
  <ModelArmor>
    <TemplateName>projects/{project}/locations/{location}/templates/{template-name}</TemplateName>
  </ModelArmor>
  <LLMResponseSource>{jsonPath('$.candidates[-1].content.parts[-1].text',response.event.current.data,true)}</LLMResponseSource>
  <ContinuousScan>true</ContinuousScan>
</SanitizeModelResponse>
```

### Fault rule and error response

Adapted (not in the official docs): the conditions use the `SanitizeModelResponse.POLICY_NAME.failed` variable (policy `sanitize-response`) and the `FilterMatched` fault name from this page's tables; the step name is renamed to match.

```xml
<FaultRule name="SanitizeModelResponse Faults">
    <Step>
        <Name>SMR-CustomFilterMatchedErrorResponse</Name>
        <Condition>(fault.name = "FilterMatched")</Condition>
    </Step>
    <Condition>(SanitizeModelResponse.sanitize-response.failed = true)</Condition>
</FaultRule>
```

```json
{
  "fault": {
    "faultstring": "SanitizeModelResponse[sanitize-response]: unable to resolve variable [variable_name]",
    "detail": {
      "errorcode": "steps.sanitizemodelresponse.UnresolvedVariable"
    }
  }
}
```

Model Armor can override the error code and message; they populate the `sanitizationMetadata` flow variables:

```text
{
"sanitizationResult": {
  "filterMatchState": "MATCH_FOUND",
  "filterResults": {...},
  "sanitizationMetadata": {
    "errorCode": "890",
    "errorMessage": "get out"
  },
  "invocationResult": "SUCCESS"
  }
}
```

## Options / Props

### Attributes

| Attribute | Default | Required? | Description |
|---|---|---|---|
| `name` | N/A | Required | Internal policy name (letters, numbers, spaces, hyphens, underscores, periods; at most 255 characters). |
| `continueOnError` | false | Optional | `false` returns an error when the policy fails; `true` continues flow execution. |
| `enabled` | true | Optional | `true` enforces the policy; `false` turns it off. |
| `async` | false | Deprecated | This attribute is deprecated. |

### Child elements

| Element | Required? | Type | Default | Description |
|---|---|---|---|---|
| `<DisplayName>` | Optional | String | `name` attribute | Label in the proxy editor. |
| `<IgnoreUnresolvedVariables>` | Optional | Boolean | False | Whether processing continues when the template name or Model Armor payload variable is unresolved. |
| `<ModelArmor>` | Required | Complex object | N/A | Contains `<TemplateName>`. |
| `<TemplateName>` | Required | String | N/A | Model Armor template, `projects/{project}/locations/{location}/templates/{template-name}`; may use flow variables. |
| `<UserPromptSource>` | Optional | String | N/A | Payload location of the user prompt text, sent to Model Armor as context. If omitted, only the LLM response is sanitized and the policy still deploys and runs. String text values only; supports message template syntax (variables, JSON Path functions). |
| `<LLMResponseSource>` | Optional | String | `{jsonPath('$.candidates[-1].content.parts',response.content)}` | Payload location of the LLM response text (default is the Agent Platform `generateContent` JSON path). String text values only. |
| `<FunctionCallSource>` | Optional | String | `{jsonPath('$.candidates[-1].content.parts[-1].functionCall.args',response.content)}` | Fallback when `<LLMResponseSource>` returns empty on function-calling turns. |
| `<ContinuousScan>` | Optional | Boolean | False | `true` checks the whole SSE stream with Model Armor streaming sanitization. Applies only in an SSE `EventFlow`; no effect elsewhere. Exists only on this policy, not on SanitizeUserPrompt. |

### `<ContinuousScan>` behavior

| Behavior | `false` (default): each event separately | `true`: whole stream |
|---|---|---|
| How text is checked | Each event on its own, without the text of earlier events. | The whole stream, with the text of earlier events as context. |
| When the client receives an event | After that event's own check. | After Model Armor has checked it. |
| Model Armor requests | One per event. | One per response. |
| Token limit | Per request. | No limit on the total tokens in a response. |

| Streaming format | `<LLMResponseSource>` |
|---|---|
| Gemini (`streamGenerateContent?alt=sse`) | `{jsonPath('$.candidates[-1].content.parts[-1].text',response.event.current.data,true)}` |
| OpenAI-compatible chat completions | `{jsonPath('$.choices[-1].delta.content',response.event.current.data,true)}` |
| Anthropic Claude | `{jsonPath('$.delta.text',response.event.current.data,true)}` |

| Error type (`ContinuousScan` `true`) | Examples | How it's handled |
|---|---|---|
| Transient | A dropped connection to Model Armor, or Model Armor temporarily unavailable. | Retried: Apigee reconnects and checks the not-yet-delivered text again. Up to two times per response, regardless of `continueOnError`. If it keeps failing, the error becomes terminal. |
| Terminal | A filter match, an authentication or permission error, an exceeded Model Armor quota, or no response from Model Armor within the 60-second timeout. | Not retried; the check ends and `continueOnError` determines what the client receives. |

| `continueOnError` | What the client receives |
|---|---|
| `false` (default) | The events that passed the check, then an SSE event with the fault (for example `steps.sanitize.model.response.FilterMatched`, `steps.sanitize.modelarmor.ModelArmorAPIFailed`, `steps.sanitize.modelarmor.AuthenticationFailure`); the stream ends. No unchecked or matching text is delivered. |
| `true` | The complete response, including the matching text and anything after it. Terminal errors don't raise a fault and the rest passes through unchecked. The policy sets `SanitizeModelResponse.POLICY_NAME.failed` to `true`. |

### Flow variables (read-only)

| Variable name | Description |
|---|---|
| `SanitizeModelResponse.POLICY_NAME.templateUsed` | Model Armor template used, for example `projects/myproject/locations/us-west1/templates/mytemplate`. |
| `SanitizeModelResponse.POLICY_NAME.userPrompt` | Prompt content sent to Model Armor. |
| `SanitizeModelResponse.POLICY_NAME.modelResponse` | LLM response content sent to Model Armor. |
| `SanitizeModelResponse.POLICY_NAME.responseFromModelArmor` | JSON response from Model Armor (most recent one with `<ContinuousScan>` `true`). |
| `SanitizeModelResponse.POLICY_NAME.filterMatchState` | `MATCH_FOUND` or `NO_MATCH_FOUND`. |
| `SanitizeModelResponse.POLICY_NAME.invocationResult` | `SUCCESS` (all filters executed), `PARTIAL` (some skipped or failed), `FAILURE` (all skipped or failed). |
| `SanitizeModelResponse.POLICY_NAME.raiFilterResult.executionState` | Rai filter execution result: `EXECUTION_SUCCESS` or `EXECUTION_SKIPPED`. |
| `SanitizeModelResponse.POLICY_NAME.raiFilterResult.matchState` | Rai filter match state: `MATCH_FOUND` or `NO_MATCH_FOUND`. |
| `SanitizeModelResponse.POLICY_NAME.sdpFilterResult.inspectResult.executionState` | Sdp filter inspect result execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeModelResponse.POLICY_NAME.sdpFilterResult.inspectResult.matchState` | Sdp filter inspect result match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeModelResponse.POLICY_NAME.sdpFilterResult.deidentifyResult.executionState` | Sdp filter de identify result execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeModelResponse.POLICY_NAME.sdpFilterResult.deidentifyResult.matchState` | Sdp filter de identify result match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeModelResponse.POLICY_NAME.piAndJailbreakFilterResult.executionState` | Prompt injection and Jailbreak filter execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeModelResponse.POLICY_NAME.piAndJailbreakFilterResult.matchState` | Prompt injection and Jailbreak filter match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeModelResponse.POLICY_NAME.csamFilterFilterResult.executionState` | CSAM filter execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeModelResponse.POLICY_NAME.csamFilterFilterResult.matchState` | CSAM filter match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeModelResponse.POLICY_NAME.maliciousUriFilterResult.executionState` | Malicious URI filter execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeModelResponse.POLICY_NAME.maliciousUriFilterResult.matchState` | Malicious URI filter match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeModelResponse.POLICY_NAME.sanitizationMetadata.errorCode` | Custom overridden error code if present in the Model Armor response. |
| `SanitizeModelResponse.POLICY_NAME.sanitizationMetadata.errorMessage` | Custom overridden error code if present in the Model Armor response (source wording). |
| `SanitizeModelResponse.POLICY_NAME.csamFilterMatched` | Boolean: CSAM filter matched. |
| `SanitizeModelResponse.POLICY_NAME.maliciousURIs` | Appended list of malicious URIs detected. |
| `SanitizeModelResponse.POLICY_NAME.maliciousURIsDetected` | Boolean: malicious URI filter matched. |
| `SanitizeModelResponse.POLICY_NAME.matchesFound` | Boolean: any filter matched. |
| `SanitizeModelResponse.POLICY_NAME.promptInjectionDetected` | Boolean: prompt injection filter matched. |
| `SanitizeModelResponse.POLICY_NAME.promptInjectionConfidence` | Confidence level of prompt injection detection. |
| `SanitizeModelResponse.POLICY_NAME.raiMatchesFound` | Boolean: RAI filter matched. |
| `SanitizeModelResponse.POLICY_NAME.requestSentToModelArmor` | JSON request sent to Model Armor (most recent one with `<ContinuousScan>` `true`). |
| `SanitizeModelResponse.POLICY_NAME.sanitizeOperation` | `SANITIZE_USER_PROMPT` or `SANITIZE_MODEL_RESPONSE`. |
| `SanitizeModelResponse.POLICY_NAME.streamReplacements` | Number of reconnects to Model Armor with `<ContinuousScan>` `true`; set only if reconnected. |
| `SanitizeModelResponse.POLICY_NAME.lastStreamReplacementCause` | Error that caused the most recent reconnect; set only if reconnected. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.sanitize.model.response.FilterMatched` | `400` | The user prompt does not pass the Model Armor template check (source wording). |
| `steps.sanitize.model.response.SanitizationResponseParsingFailed` | `500` | The Model Armor response cannot be parsed. |
| `steps.sanitize.model.response.FailedToExtractUserPrompt` | `500` | Automatic user prompt extraction for the default value failed. |
| `steps.sanitize.model.response.FailedToExtractLLMResponse` | `500` | Automatic model response extraction for the default value failed. |
| `steps.sanitize.model.response.InternalError` | `500` | Internal server error. |
| `steps.sanitize.model.response.ModelArmorTemplateNameExtractionFailed` | `500` | The template name cannot be resolved. |
| `steps.sanitize.model.response.AuthenticationFailure` | `500` | The service account does not have permission to call the Model Armor API. |
| `steps.sanitize.model.response.ModelArmorAPIFailed` | `500` | The Model Armor API throws an error. |
| `steps.sanitize.model.response.ModelArmorCalloutError` | `500` | The Model Armor API call fails. |
| `steps.sanitize.modelarmor.ServiceUnavailable` | `500` | The Model Armor service is unavailable. |

### Deployment errors

| Error name | Cause |
|---|---|
| `The ModelArmor/TemplateName element is required.` | The `<TemplateName>` element in `<ModelArmor>` is not present. |
| `The TemplateName element value is required.` | The `<TemplateName>` value is empty. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="FAULT_NAME"` | `FAULT_NAME` is the last part of the fault code in the runtime errors table. | `fault.name Matches "FilterMatched"` |
| `SanitizeModelResponse.POLICY_NAME.failed` | `POLICY_NAME` is the name of the policy that threw the fault. | `SanitizeModelResponse.sanitize-response.failed = true` |

## Notes

- Corrected from the official docs: the source's fault rule uses `<Condition>(fault.name = "SetVariableFailed")</Condition>` in a step named `SMR-CustomSetVariableErrorResponse` and `<Condition>(sanitizemodelresponse.failed = true)</Condition>`. Neither matches this page's error contract (fault variable `SanitizeModelResponse.POLICY_NAME.failed`; `FAULT_NAME` is the last part of a runtime fault code such as `steps.sanitize.model.response.FilterMatched`), so the rule uses `SanitizeModelResponse.sanitize-response.failed` (the policy name in the source's error example) and `FilterMatched`.
- Applies to Apigee and Apigee hybrid (1.15.1 and later); Apigee Edge is documented separately.
- With a forward proxy configured for the environment, outbound Model Armor calls are routed through it with no policy-level configuration; applicable for Apigee and Apigee hybrid 1.16.10 and later, and 1.17.0 and later.
- Permissive: `<IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>` (used in the default policy) lets processing continue when a variable is unresolved. `continueOnError="true"` with `<ContinuousScan>` `true` lets the matching text and the rest of the response through unchecked.
- With `<ContinuousScan>` `true`, Apigee delivers each SSE event whole, unchanged and in order after Model Armor checks it (events may arrive slightly later; time to first token can be longer), and the policy does not deliver Sensitive Data Protection de-identified (redacted) text. With `false` there are no reconnect retries and with `continueOnError="true"` a match affects only that event.
- Quotas: with `true`, a whole streamed response counts as one Model Armor request plus one per reconnect; with `false` every SSE event is one request. Without `true`, each request is subject to the Model Armor token limits.
- Trap the `errorcode` part of the error response; do not rely on `faultstring`. Flow variables can feed the DataCapture policy for custom analytics reports.
- The `<LLMResponseSource>` and `<UserPromptSource>` message-template examples in the source (`{jsonpath('$.input.prompt.text',request.content,false)}`) are generic examples; the default policy block (same as the syntax block without `<ContinuousScan>`) is omitted.
- Model Armor itself (templates, quotas) belongs to the Google Cloud security documentation (skill `gcp-security-compliance`); this page only covers the Apigee policy.
- Source inconsistency: the `<ContinuousScan>` table names the fault "`steps.sanitize.modelarmor.ModelArmorAPIFailed`", while the runtime errors table lists "`steps.sanitize.model.response.ModelArmorAPIFailed`".
- Source inconsistency: the example fault rule uses `(fault.name = "SetVariableFailed")` and `(sanitizemodelresponse.failed = true)`, and the example error code is `steps.sanitizemodelresponse.UnresolvedVariable`; the fault variables table gives `SanitizeModelResponse.POLICY_NAME.failed` (for example `SanitizeModelResponse.sanitize-response.failed = true`), and neither `SetVariableFailed` nor `UnresolvedVariable` is in the runtime errors table. The fault rule above is corrected (see the Corrected line); the error response example is kept verbatim.
- Source inconsistency: this page describes `SanitizeModelResponse.POLICY_NAME.requestSentToModelArmor` as "the JSON request sent to Model Armor"; the SanitizeUserPrompt policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy, retrieved 2026-11-30) describes its `requestSentToModelArmor` variable as a "Boolean value indicating whether a request was sent to Model Armor." See [sanitize-user-prompt-policy.md](./sanitize-user-prompt-policy.md).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-llm-response-policy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the fault variables table's `fault.name` example is `fault.name Matches "UnresolvedVariable"`, but `UnresolvedVariable` is not in this page's runtime errors table; the example uses `FilterMatched`, which is.
- `<FunctionCallSource>` is supported on Apigee, and on Apigee hybrid version 1.16.14 and later, and version 1.17.0 and later.

## Related

- [sanitize-user-prompt-policy.md](./sanitize-user-prompt-policy.md)
- [llm-token-quota-policy.md](./llm-token-quota-policy.md)
