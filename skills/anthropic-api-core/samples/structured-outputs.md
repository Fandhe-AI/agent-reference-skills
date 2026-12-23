<!-- source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs / last verified: 2026-12-23 -->

# Structured JSON Outputs

Constrain Claude's response to a JSON Schema (`output_config.format`, or the SDK's `parse()` helper with a typed model) and read the JSON from the response.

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

```typescript
import { z } from "zod";
import { zodOutputFormat } from "@anthropic-ai/sdk/helpers/zod";

const ContactInfoSchema = z.object({
  name: z.string(),
  email: z.string(),
  plan_interest: z.string(),
  demo_requested: z.boolean()
});

const client = new Anthropic();

const response = await client.messages.parse({
  model: "claude-opus-5-6",
  max_tokens: 1024,
  messages: [
    {
      role: "user",
      content:
        "Extract the key information from this email: " +
        "John Smith (john@example.com) is interested in our Enterprise plan " +
        "and wants to schedule a demo for next Tuesday at 2pm."
    }
  ],
  output_config: { format: zodOutputFormat(ContactInfoSchema) }
});

// Automatically parsed and validated
console.log(response.parsed_output);
```

Response text block content:

```json
{"name":"John Smith","email":"john@example.com","plan_interest":"Enterprise","demo_requested":true}
```

## Notes

- Check `stop_reason` before using the parsed output: a `refusal`, `max_tokens`, or (on models later than Claude 5.5) `schema_enforcement_failed` response does not necessarily match the schema.
- `parse()` takes a typed model (Python `output_format=Model`, TypeScript `output_config.format` with `zodOutputFormat`) and returns `parsed_output`; the SDK sends the schema as `output_config.format`.
- `output_config.format` with `type: "json_schema"` controls the shape of Claude's own text response; it is independent of tool calling — the response still arrives as a normal `text` content block, constrained to the schema (see the first note for the cases where it may not match).
- Combining structured outputs with strict tool use (`tools[].strict: true`) is possible in the same request but is a tool-use topic; see the `anthropic-api-tools-mcp` skill for tool definitions and the agentic tool-call loop.
- Example from the Claude API (platform.claude.com) `build-with-claude/structured-outputs` page.
