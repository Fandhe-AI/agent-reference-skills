---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy
---

# SanitizeUserPrompt policy

The SanitizeUserPrompt policy uses Model Armor to evaluate user prompts sent to generative AI models for harmful content, protecting AI applications. It works together with the SanitizeModelResponse policy. This is an Extensible policy (cost or utilization implications depend on your Apigee license). The page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. Supported on Apigee and on Apigee hybrid version 1.15.1 and later.

## Signature / Usage

Before use: create a Model Armor template, set the API endpoint for the Model Armor service, enable the Model Armor API, and create a SanitizeModelResponse policy before you deploy the SanitizeUserPrompt policy. The service account used to deploy Apigee proxies needs `roles/modelarmor.user` and `roles/modelarmor.viewer`.

### Syntax

```xml
<SanitizeUserPrompt async="false" continueOnError="false" enabled="true" name="sanitize-text">
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <DisplayName>Sanitize-Text-sample</DisplayName>
  <ModelArmor>
    <TemplateName>projects/{project}/locations/{location}/templates/{template-name}</TemplateName>
  </ModelArmor>
  <UserPromptSource>{jsonPath('$.contents[-1].parts[-1].text',request.content)}</UserPromptSource>
  <FunctionResponseSource>{jsonPath('$.contents[-1].parts[-1].functionResponse.response',request.content)}</FunctionResponseSource>
</SanitizeUserPrompt>
```

### Defaults for prompt extraction

This example uses all default values for model detection and prompt extraction:

```xml
<SanitizeUserPrompt async="false" continueOnError="false" enabled="true" name="sanitize-text">
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <DisplayName>Sanitize-Text-sample</DisplayName>
  <ModelArmor>
    <TemplateName>projects/{project}/locations/{location}/templates/{template-name}</TemplateName>
  </ModelArmor>
</SanitizeUserPrompt>
```

### Template name from flow variables

```xml
<ModelArmor>
  <TemplateName>projects/{organization.name}/locations/{system.region.name}/templates/{id}</TemplateName>
</ModelArmor>
```

### Fault rule and error response

Adapted (not in the official docs): the conditions use the `SanitizeUserPrompt.POLICY_NAME.failed` variable (policy `sanitize-text`, defined above) and the `FilterMatched` fault name from this page's tables; the step name is renamed to match.

```xml
<FaultRule name="SanitizeUserPrompt Faults">
    <Step>
        <Name>SUP-CustomFilterMatchedErrorResponse</Name>
        <Condition>(fault.name = "FilterMatched")</Condition>
    </Step>
    <Condition>(SanitizeUserPrompt.sanitize-text.failed = true)</Condition>
</FaultRule>
```

```json
{
  "fault": {
    "faultstring": "SanitizeUserPrompt[sanitize-prompt]: unable to resolve variable [variable_name]",
    "detail": {
      "errorcode": "steps.sanitizeuserprompt.UnresolvedVariable"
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
| `<ModelArmor>` | Required | String (source wording) | N/A | Contains `<TemplateName>`. |
| `<TemplateName>` | Required | String | N/A | Model Armor template used to sanitize the user prompt; may be templated with flow variables, for example `projects/{organization.name}/locations/{system.region.name}/templates/{id}`. |
| `<UserPromptSource>` | Optional | String | `{jsonPath('$.contents[-1].parts[-1].text',request.content)}` | Payload location of the user prompt text. String text values only; supports message template syntax (variables, JSON Path functions), for example `{jsonpath('$.input.prompt.text',request.content,false)}`. |
| `<FunctionResponseSource>` | Optional | String | `{jsonPath('$.contents[-1].parts[-1].functionResponse.response',request.content)}` | Fallback when `<UserPromptSource>` returns empty, on function-calling turns where the last content entry holds a function response instead of text. Supports message template syntax. |

### Flow variables (read-only)

| Variable name | Description |
|---|---|
| `SanitizeUserPrompt.POLICY_NAME.templateUsed` | Model Armor template used, for example `projects/myproject/locations/us-west1/templates/mytemplate`. |
| `SanitizeUserPrompt.POLICY_NAME.userPrompt` | Prompt content sent to Model Armor. |
| `SanitizeUserPrompt.POLICY_NAME.modelResponse` | LLM response content sent to Model Armor. |
| `SanitizeUserPrompt.POLICY_NAME.responseFromModelArmor` | JSON response from Model Armor. |
| `SanitizeUserPrompt.POLICY_NAME.filterMatchState` | `MATCH_FOUND` or `NO_MATCH_FOUND`. |
| `SanitizeUserPrompt.POLICY_NAME.invocationResult` | `SUCCESS` (all filters executed), `PARTIAL` (some skipped or failed), `FAILURE` (all skipped or failed). |
| `SanitizeUserPrompt.POLICY_NAME.raiFilterResult.executionState` | Rai filter execution result: `EXECUTION_SUCCESS` or `EXECUTION_SKIPPED`. |
| `SanitizeUserPrompt.POLICY_NAME.raiFilterResult.matchState` | Rai filter match state: `MATCH_FOUND` or `NO_MATCH_FOUND`. |
| `SanitizeUserPrompt.POLICY_NAME.sdpFilterResult.inspectResult.executionState` | Sdp filter inspect result execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeUserPrompt.POLICY_NAME.sdpFilterResult.inspectResult.matchState` | Sdp filter inspect result match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeUserPrompt.POLICY_NAME.sdpFilterResult.deidentifyResult.executionState` | Sdp filter de identify result execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeUserPrompt.POLICY_NAME.sdpFilterResult.deidentifyResult.matchState` | Sdp filter de identify result match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeUserPrompt.POLICY_NAME.piAndJailbreakFilterResult.executionState` | Prompt injection and Jailbreak filter execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeUserPrompt.POLICY_NAME.piAndJailbreakFilterResult.matchState` | Prompt injection and Jailbreak filter match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeUserPrompt.POLICY_NAME.csamFilterFilterResult.executionState` | CSAM filter execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeUserPrompt.POLICY_NAME.csamFilterFilterResult.matchState` | CSAM filter match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeUserPrompt.POLICY_NAME.maliciousUriFilterResult.executionState` | Malicious URI filter execution state (`EXECUTION_SUCCESS` / `EXECUTION_SKIPPED`). |
| `SanitizeUserPrompt.POLICY_NAME.maliciousUriFilterResult.matchState` | Malicious URI filter match state (`MATCH_FOUND` / `NO_MATCH_FOUND`). |
| `SanitizeUserPrompt.POLICY_NAME.sanitizationMetadata.errorCode` | Custom overridden error code if present in the Model Armor response. |
| `SanitizeUserPrompt.POLICY_NAME.sanitizationMetadata.errorMessage` | Custom overridden error code if present in the Model Armor response (source wording). |
| `SanitizeUserPrompt.POLICY_NAME.csamFilterMatched` | Boolean: CSAM filter matched. |
| `SanitizeUserPrompt.POLICY_NAME.maliciousURIs` | Appended list of malicious URIs detected. |
| `SanitizeUserPrompt.POLICY_NAME.maliciousURIsDetected` | Boolean: malicious URI filter matched. |
| `SanitizeUserPrompt.POLICY_NAME.matchesFound` | Boolean: any filter matched. |
| `SanitizeUserPrompt.POLICY_NAME.promptInjectionDetected` | Boolean: prompt injection filter matched. |
| `SanitizeUserPrompt.POLICY_NAME.promptInjectionConfidence` | Confidence level of prompt injection detection. |
| `SanitizeUserPrompt.POLICY_NAME.raiMatchesFound` | Boolean: RAI filter matched. |
| `SanitizeUserPrompt.POLICY_NAME.requestSentToModelArmor` | Boolean: whether a request was sent to Model Armor. |
| `SanitizeUserPrompt.POLICY_NAME.sanitizeOperation` | `SANITIZE_USER_PROMPT` or `SANITIZE_MODEL_RESPONSE`. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.sanitize.user.prompt.response.FilterMatched` | `400` | The user prompt does not pass the Model Armor template check. |
| `steps.sanitize.user.prompt.SanitizationResponseParsingFailed` | `500` | The Model Armor response cannot be parsed. |
| `steps.sanitize.user.prompt.FailedToExtractUserPrompt` | `500` | Automatic user prompt extraction for the default value failed. |
| `steps.sanitize.user.prompt.InternalError` | `500` | Internal server error. |
| `steps.sanitize.modelarmor.ModelArmorTemplateNameExtractionFailed` | `500` | The template name cannot be resolved. |
| `steps.sanitize.modelarmor.AuthenticationFailure` | `500` | The service account does not have permission to call the Model Armor API. |
| `steps.sanitize.modelarmor.ModelArmorAPIFailed` | `500` | The Model Armor API throws an error. |
| `steps.sanitize.modelarmor.ModelArmorCalloutError` | `500` | The Model Armor API call fails. |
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
| `SanitizeUserPrompt.POLICY_NAME.failed` | `POLICY_NAME` is the name of the policy that threw the fault. | `SanitizeUserPrompt.sanitize-prompt.failed = true` |

## Notes

- Corrected from the official docs: the source's fault rule uses `<Condition>(fault.name = "SetVariableFailed")</Condition>` in a step named `SUP-CustomSetVariableErrorResponse` and `<Condition>(sanitizeuserprompt.failed = true)</Condition>`. Neither matches this page's error contract (fault variable `SanitizeUserPrompt.POLICY_NAME.failed`; `FAULT_NAME` is the last part of a runtime fault code such as `steps.sanitize.user.prompt.response.FilterMatched`), so the rule uses `SanitizeUserPrompt.sanitize-text.failed` (`sanitize-text` is the policy name in the source's syntax samples on this page; the error example and fault variables table use `sanitize-prompt`) and `FilterMatched`. Replace the name with that of your own SanitizeUserPrompt policy.
- Applies to Apigee and Apigee hybrid (1.15.1 and later); Apigee Edge is documented separately.
- With a forward proxy configured for the environment, outbound Model Armor calls are routed through it with no policy-level configuration; applicable for Apigee and Apigee hybrid 1.16.10 and later, and 1.17.0 and later.
- Permissive: `<IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>` (used in the default policy) lets processing continue when a variable is unresolved; `continueOnError="true"` lets the flow continue after a policy failure.
- Sanitize function response data (`<FunctionResponseSource>`): the source says it contains untrusted external data from APIs and databases.
- Trap the `errorcode` part of the error response; do not rely on `faultstring`. Flow variables can feed the DataCapture policy for custom analytics reports.
- `<ModelArmor>` is typed `String` in the source's table although it contains `<TemplateName>`; the Parent Element cell is empty in the source.
- Model Armor itself (templates, quotas) belongs to the Google Cloud security documentation (skill `gcp-security-compliance`); this page only covers the Apigee policy.
- Source inconsistency: the example fault rule uses `(fault.name = "SetVariableFailed")` and `(sanitizeuserprompt.failed = true)`, and the example error code is `steps.sanitizeuserprompt.UnresolvedVariable`; the fault variables table gives `SanitizeUserPrompt.POLICY_NAME.failed` (for example `SanitizeUserPrompt.sanitize-prompt.failed = true`), and the runtime errors table lists only `steps.sanitize.user.prompt.*` and `steps.sanitize.modelarmor.*` codes, with neither `SetVariableFailed` nor `UnresolvedVariable`. The fault rule above is corrected (see the Corrected line); the error response example is kept verbatim.
- Source inconsistency: this page describes `SanitizeUserPrompt.POLICY_NAME.requestSentToModelArmor` as a "Boolean value indicating whether a request was sent to Model Armor."; the SanitizeModelResponse policy reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-llm-response-policy, retrieved 2026-11-30) says its `requestSentToModelArmor` variable "Specifies the JSON request sent to Model Armor." See [sanitize-llm-response-policy.md](./sanitize-llm-response-policy.md).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/sanitize-user-prompt-policy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the fault variables table's `fault.name` example is `fault.name Matches "UnresolvedVariable"`, but `UnresolvedVariable` is not in this page's runtime errors table; the example uses `FilterMatched`, which is.
- `<FunctionResponseSource>` is supported on Apigee, and on Apigee hybrid version 1.16.14 and later, and version 1.17.0 and later.

## Related

- [sanitize-llm-response-policy.md](./sanitize-llm-response-policy.md)
- [llm-token-quota-policy.md](./llm-token-quota-policy.md)
