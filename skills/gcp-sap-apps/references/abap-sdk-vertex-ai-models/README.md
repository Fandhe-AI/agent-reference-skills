# abap-sdk-vertex-ai-models

| Name | Description | Path |
| --- | --- | --- |
| Gemini: send requests | `/GOOG/CL_GENERATIVE_MODEL`: prompt, system instructions, safety settings, generation config, seed, thinking (BTP v1.1 and on-premises v1.16) | [gemini-send-requests.md](./gemini-send-requests.md) |
| Gemini: multimodal and history | Raw data and Cloud Storage input, response MIME type / schema, `COUNT_TOKENS`, `ADD_CONTENT_HISTORY` | [gemini-multimodal-and-history.md](./gemini-multimodal-and-history.md) |
| Gemini: responses and samples | `/GOOG/CL_MODEL_RESPONSE` getters and a multimodal sample with safety settings | [gemini-responses-and-samples.md](./gemini-responses-and-samples.md) |
| Claude: send requests | `/GOOG/CL_MODEL_CLAUDE`: prompt, generation config, inline data, stop sequences, examples, assistant text, Anthropic version | [claude-send-requests.md](./claude-send-requests.md) |
| Claude: responses and samples | `/GOOG/CL_RESPONSE_CLAUDE` getters and a multimodal sample | [claude-receive-response-and-samples.md](./claude-receive-response-and-samples.md) |
| Gemma: setup and model classes | Agent Platform / Cloud Run / Gemini API options, RFC destinations, service map, `/GOOG/CL_GEMMA_ON_VERTEXAI` and `/GOOG/CL_GEMMA_ON_CLOUDRUN` | [gemma-setup-and-instantiate.md](./gemma-setup-and-instantiate.md) |
| Gemma: requests and responses | Prompt, system instructions, generation config, multimodal parts, tokens, `/GOOG/CL_GEMMA_RESPONSE`, demo, pricing, quotas | [gemma-requests-and-responses.md](./gemma-requests-and-responses.md) |
| Function calling: SAP function modules | Declare and auto-invoke SAP function modules with Gemini / Claude / Gemma (BTP: Gemini only) | [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md) |
| Function calling: thought signature and chaining | `thoughtSignature` handling and automatic function chaining (on-premises or any cloud edition only) | [function-calling-thought-signature-and-chaining.md](./function-calling-thought-signature-and-chaining.md) |
| Function calling on BTP: OData service | Build the OData service, entities, deep entity logic (SAP BTP v1.1) | [function-calling-btp-odata-service.md](./function-calling-btp-odata-service.md) |
| Function calling on BTP: consume and invoke OData | Service consumption model, communication scenario, OData function declaration and sample (SAP BTP v1.1) | [function-calling-btp-odata-declare-invoke.md](./function-calling-btp-odata-declare-invoke.md) |
