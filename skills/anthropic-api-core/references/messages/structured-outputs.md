<!-- source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs / last verified: 2026-12-23 -->

# Structured outputs

Get responses from Claude as JSON that follows your schema. Two complementary features: JSON outputs (`output_config.format`) set the format of Claude's response; strict tool use (`strict: true`) validates tool names and inputs. Usable independently or together. Check the stop reason before you parse.

## Signature / Usage

```python
from pydantic import BaseModel
# ...


class ContactInfo(BaseModel):
    name: str
    email: str
    plan_interest: str
    demo_requested: bool


client = Anthropic()

response = client.messages.parse(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": (
                "Extract the key information from this email: "
                "John Smith (john@example.com) is interested in our Enterprise plan "
                "and wants to schedule a demo for next Tuesday at 2pm."
            ),
        }
    ],
    output_format=ContactInfo,
)

print(response.parsed_output)
```

SDK helpers wrap the raw schema: Python `client.messages.parse(output_format=PydanticModel)`, TypeScript `client.messages.parse({ output_config: { format: zodOutputFormat(ZodSchema) } })` (or `jsonSchemaOutputFormat()`), Java `outputConfig(Class<T>)`, Ruby `output_config: {format: Anthropic::BaseModel subclass}`, PHP classes implementing `StructuredOutputModel`, C# `Create<T>()` generic overload, Go struct reflection (beta) or raw `output_config`. Parsed results are exposed via `response.parsed_output` (Python/TS/Ruby) or `parsedOutput()` (PHP).

Combine with strict tool use by adding `"strict": true` and `additionalProperties: false` on a tool's `input_schema`; Claude may then call the tool with guaranteed-valid parameters and/or return schema-valid JSON text.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `output_config.format.type` | `"json_schema"` | JSON output format type |
| `output_config.format.schema` | object | JSON Schema (subset — see Notes) |
| `tools[].strict` | boolean | Enable strict schema validation for a tool's `input_schema` |

## Notes

- Migrating from beta: move the schema from `output_format` to `output_config.format` (no beta header). The deprecated API field `output_format` still works only with the `structured-outputs-2025-11-13` beta header (400 without it). A Pydantic `output_format=Model` passed to `parse()` / `stream()` needs no change.
- Supported models: claude-fable-5-2 / 5-1 / 5, claude-mythos-5-2 / 5-1 / 5, claude-mythos-preview, claude-opus-5-6 / 5-5 / 5 / 4-8 / 4-7 / 4-6 / 4-5-20251101, claude-sonnet-5-6 / 5-5 / 5 / 4-6, claude-haiku-5-5 / 4-5-20251001. Platforms: Claude API, Amazon Bedrock (including `bedrock-runtime`), Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed and Google managed), Microsoft Foundry.
- ZDR eligible (restrictions apply to Covered Models) and HIPAA eligible; only JSON schemas are cached (up to 24h). Don't put PHI in schema property names, `enum` / `const` values, or `pattern` regexes.
- **Supported JSON Schema subset:** all basic types; `enum` (primitives only, case-sensitive); `const`; `anyOf`/`allOf` (no `allOf` with `$ref`); `$ref`/`$def`/`definitions` (no external `$ref`); `default`; `required`; `additionalProperties: false` (objects, mandatory); string formats `date-time`, `time`, `date`, `duration`, `email`, `hostname`, `uri`, `ipv4`, `ipv6`, `uuid`; array `minItems` (0 or 1 only); regex `pattern` (no lookaround, named groups, backreferences, recursion).
- **Not supported (400):** recursive schemas, `oneOf`, `not`, complex enum types, external `$ref`, numeric constraints (`minimum`, `maximum`, `multipleOf`), array constraints beyond `minItems` 0 / 1, `additionalProperties` other than `false`. `minLength` / `maxLength` are accepted but not enforced, so check string lengths in your own code.
- SDK auto-transformation (most SDK helpers; not Java, which rejects unsupported constraints in local validation): removes unsupported constraints, appends them to the field description, adds `additionalProperties: false`, filters string formats, and, for helpers that validate, checks the response against the original schema.
- Claude 5.5 and earlier: grammar compilation is cached 24h from last use; cache invalidates on schema or tool-set changes (not on `description`-only edits). Models later than Claude 5.5 compile again after any schema change, including a `description` (and can recompile an unchanged schema).
- Compilation errors: all models can return 429 `schema_compilation_rate_limit_exceeded` (529 on Google Cloud Google managed and Amazon Bedrock); models later than Claude 5.5 can also return 529 `overloaded_error` while the API is busy compiling.
- Claude receives an injected system prompt describing the expected format, adding input tokens; changing `output_config.format` invalidates prompt caching for that thread.
- Incompatible with JSON outputs: citations (400) and message prefilling. With server tools, check which `text` block holds the JSON.
- Invalid output: at `refusal`, `max_tokens`, or `schema_enforcement_failed` the output might not match the schema; some values might not match even at `end_turn` (e.g. enum capitalization on Claude 5.5 and earlier).
- Source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/sdk-helpers (retrieved 2026-12-23)

## Related

- [Working with messages](./working-with-messages.md)
- [Handling stop reasons](./handling-stop-reasons.md)
- [Structured outputs on later models](./structured-outputs-later-models.md)

Tool use・Agent Skills・MCP の詳細は anthropic-api-tools-mcp スキルを参照（strict tool use の詳細ページを含む）。
