# Python plugin SDK: Gemini helpers

## Signature / Usage

### DEFAULT_GEMINI_BASE_URL

`from hermes_sdk.gemini import DEFAULT_GEMINI_BASE_URL`

```python
DEFAULT_GEMINI_BASE_URL = 'https://generativelanguage.googleapis.com/v1beta'
```

### GEMINI_DEFAULT_MAX_OUTPUT_TOKENS

`from hermes_sdk.gemini import GEMINI_DEFAULT_MAX_OUTPUT_TOKENS`

```python
GEMINI_DEFAULT_MAX_OUTPUT_TOKENS = 65535
```

### OUTPUT_BUDGET_HOP_TOKENS

`from hermes_sdk.gemini import OUTPUT_BUDGET_HOP_TOKENS`

```python
OUTPUT_BUDGET_HOP_TOKENS = 32768
```

### VERTEX_EXPRESS_BASE_URL

`from hermes_sdk.gemini import VERTEX_EXPRESS_BASE_URL`

```python
VERTEX_EXPRESS_BASE_URL = 'https://aiplatform.googleapis.com/v1beta1/publishers/google'
```

### bare_gemini_model_id

`from hermes_sdk.gemini import bare_gemini_model_id`

```python
bare_gemini_model_id(model: Optional[str]) -> str
```

### build_gemini_thinking_config

`from hermes_sdk.gemini import build_gemini_thinking_config`

```python
build_gemini_thinking_config(model: str, reasoning_config: dict | None) -> dict | None
```

### effective_gemini_max_output_tokens

`from hermes_sdk.gemini import effective_gemini_max_output_tokens`

```python
effective_gemini_max_output_tokens(max_tokens: Optional[int], thinking_config: Any) -> int
```

### gemini_accepts_parameters_json_schema

`from hermes_sdk.gemini import gemini_accepts_parameters_json_schema`

```python
gemini_accepts_parameters_json_schema(base_url: str) -> bool
```

### gemini_requires_tool_call_ids

`from hermes_sdk.gemini import gemini_requires_tool_call_ids`

```python
gemini_requires_tool_call_ids(model: str) -> bool
```

### gemini_sampling_deprecated

`from hermes_sdk.gemini import gemini_sampling_deprecated`

```python
gemini_sampling_deprecated(model: str) -> bool
```

### gemini_thinking_config

`from hermes_sdk.gemini import gemini_thinking_config`

```python
gemini_thinking_config(model: Optional[str], reasoning_config: object) -> Optional[dict]
```

### gemini_top_thinking_level

`from hermes_sdk.gemini import gemini_top_thinking_level`

```python
gemini_top_thinking_level(model: Optional[str], reasoning_config: object, thinking_config: dict) -> dict
```

### gemini_uses_thinking_level

`from hermes_sdk.gemini import gemini_uses_thinking_level`

```python
gemini_uses_thinking_level(model: str) -> bool
```

### gemini_version

`from hermes_sdk.gemini import gemini_version`

```python
gemini_version(model: str) -> tuple[int, int]
```

### is_gemini_openai_compat_base_url

`from hermes_sdk.gemini import is_gemini_openai_compat_base_url`

```python
is_gemini_openai_compat_base_url(base_url: Any) -> bool
```

### is_gemini_studio_base_url

`from hermes_sdk.gemini import is_gemini_studio_base_url`

```python
is_gemini_studio_base_url(base_url: Any) -> bool
```

### is_native_gemini_base_url

`from hermes_sdk.gemini import is_native_gemini_base_url`

```python
is_native_gemini_base_url(base_url: str) -> bool
```

### is_vertex_express_base_url

`from hermes_sdk.gemini import is_vertex_express_base_url`

```python
is_vertex_express_base_url(base_url: str) -> bool
```

### normalize_gemini_base_url

`from hermes_sdk.gemini import normalize_gemini_base_url`

```python
normalize_gemini_base_url(base_url: Optional[str]) -> str
```

### normalize_gemini_thinking_config

`from hermes_sdk.gemini import normalize_gemini_thinking_config`

```python
normalize_gemini_thinking_config(config: Any) -> Optional[dict[str, Any]]
```

### output_budget_hops

`from hermes_sdk.gemini import output_budget_hops`

```python
output_budget_hops(max_output_tokens: Any) -> int
```

### output_budget_stale_multiplier

`from hermes_sdk.gemini import output_budget_stale_multiplier`

```python
output_budget_stale_multiplier(api_payload: Any) -> int
```

### snake_case_gemini_thinking_config

`from hermes_sdk.gemini import snake_case_gemini_thinking_config`

```python
snake_case_gemini_thinking_config(config: dict | None) -> dict | None
```

### thinking_requests_output_headroom

`from hermes_sdk.gemini import thinking_requests_output_headroom`

```python
thinking_requests_output_headroom(thinking_config: Any) -> bool
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `DEFAULT_GEMINI_BASE_URL` | — | — |
| `GEMINI_DEFAULT_MAX_OUTPUT_TOKENS` | — | — |
| `OUTPUT_BUDGET_HOP_TOKENS` | — | — |
| `VERTEX_EXPRESS_BASE_URL` | — | — |
| `bare_gemini_model_id` | — | Strip Gemini's own provider prefix from an aggregator-style model id. |
| `build_gemini_thinking_config` | — | Translate Hermes/OpenRouter-style reasoning config to Gemini thinkingConfig. |
| `effective_gemini_max_output_tokens` | — | Native `maxOutputTokens`: an omitted/invalid cap becomes the published ceiling (Gemini truncates on its low internal default); an explicit cap is raised to the ceiling when thinking is enabled so thoughts don't starve the answer. |
| `gemini_accepts_parameters_json_schema` | — | `FunctionDeclaration.parametersJsonSchema` exists only in the `v1beta` surface of generativelanguage (absent from `v1` / `v1alpha` content.proto); other versions and unknown proxies get the legacy `parameters` subset. |
| `gemini_requires_tool_call_ids` | — | Gemini 3+ needs explicit functionCall/functionResponse ids so replayed parallel tool calls pair with their responses; 2.x rejects the field. |
| `gemini_sampling_deprecated` | — | Gemini 3.6+ (Gemini 4 Argon included) ignores `temperature`/`top_p`/`top_k` and Google slated them for removal; older families (2.x, 3.0-3.5) keep them. |
| `gemini_thinking_config` | — | Native Gemini `thinkingConfig` (camelCase) for a Hermes reasoning config, or `None` when the model takes no such field or no reasoning config is set. |
| `gemini_top_thinking_level` | — | `thinking_config` with `xhigh` for the efforts above `high` on the models that take it (the shared Gemini 4+ mapping stops at `high`). |
| `gemini_uses_thinking_level` | — | Gemini 3 and every later generation steer thinking with the `thinkingLevel` enum (`thinkingBudget` is deprecated there), as do the `gemini-*-latest` aliases, which Google hot-swaps to the newest release of each variant. |
| `gemini_version` | — | (major, minor) of a Gemini model id: `gemini-4-argon` and unversioned Gemini 4+ ids such as `gemini-helium` -> (4, 0), `google/gemini-3.8-flash` -> (3, 8); (0, 0) for non-Gemini and legacy/moving unversioned ids (`gemini-flash-latest`, `gemini-exp-1206`). |
| `is_gemini_openai_compat_base_url` | — | True for Google AI Studio's OpenAI-compatible `…/openai` subpath. |
| `is_gemini_studio_base_url` | — | True only for the exact Google AI Studio (generativelanguage) hostname. |
| `is_native_gemini_base_url` | — | True when the endpoint speaks Gemini's native REST API (not `/openai`). |
| `is_vertex_express_base_url` | — | An aiplatform host speaking the native API with an API key: the bare express surface, or its `…/projects/{p}/locations/{l}` form, which reaches models served only in `global` (Gemini 4). |
| `normalize_gemini_base_url` | — | Gemini native base URL with the API version segment guaranteed. |
| `normalize_gemini_thinking_config` | — | Normalize a camelCase or snake_case Gemini thinking config dict to native camelCase. |
| `output_budget_hops` | — | Upper-bound hop count for `max_output_tokens`; 1 when it fits in a single request. |
| `output_budget_stale_multiplier` | — | Stale-timeout multiplier for a non-streaming request carrying `extra_body.max_output_tokens`. |
| `snake_case_gemini_thinking_config` | — | Convert Gemini thinking config keys to the OpenAI-compat field names. |
| `thinking_requests_output_headroom` | — | True when Gemini will spend output tokens on thinking: thought tokens bill against `maxOutputTokens`, so a global 4096/16384 cap can be consumed entirely by high thinking (`finishReason=MAX_TOKENS`, no answer). |

## Notes

- A `—` in the Description column means the source page gives no description for that declaration.
- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/gemini (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
