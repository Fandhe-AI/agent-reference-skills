---
source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs
---

# Structured outputs

Structured Outputs makes the API return responses in a specific format, such as a JSON object matching a schema you define, instead of free-form text.

## Signature / Usage

Define a schema with Pydantic (or Zod) and parse the response (invoice parsing example, Responses API with the OpenAI SDK):

```python
class Currency(str, Enum):
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"

class LineItem(BaseModel):
    description: str = Field(description="Description of the item or service")
    quantity: int = Field(description="Number of units", ge=1)
    unit_price: float = Field(description="Price per unit", ge=0)
```

```python
response = client.responses.parse(
    model="grok-4.7",
    input=[
        {"role": "system", "content": "Given a raw invoice, carefully analyze the text and extract the invoice data into JSON format."},
        {"role": "user", "content": """
Vendor: Acme Corp, 123 Main St, Springfield, IL 62704
Invoice Number: INV-2025-001
Date: 2025-02-10
Items:
- Widget A, 5 units, $10.00 each
- Widget B, 2 units, $15.00 each
Total: $80.00 USD
"""},
    ],
    text_format=Invoice,
)

invoice = response.output_parsed
print(invoice)
```

xAI SDK:

```python
response, invoice = chat.parse(Invoice)
assert isinstance(invoice, Invoice)
```

TypeScript with the Vercel AI SDK:

```javascript
const result = await generateText({
  model: xai('grok-4.7'),
  output: Output.object({ schema: InvoiceSchema }),
```

Example output:

```json
{
  "vendor_name": "Acme Corp",
  "vendor_address": {
    "street": "123 Main St",
    "city": "Springfield",
    "postal_code": "62704",
    "country": "IL"
  },
  "invoice_number": "INV-2025-001",
  "invoice_date": "2025-02-10",
  "line_items": [
    { "description": "Widget A", "quantity": 5, "unit_price": 10.0 },
    { "description": "Widget B", "quantity": 2, "unit_price": 15.0 }
  ],
  "total_amount": 80.0,
  "currency": "USD"
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `text.format` `{"type": "json_schema", "name": "...", "schema": {...}}` | object | Primary method; the model returns output matching the schema |
| `text.format` `{"type": "json_object"}` | object | Any well-formed JSON when no specific structure is needed |
| `text.format` `{"type": "text"}` | object | Default free-form text |
| `response_format=<PydanticModel>` | xAI SDK | Alternative to `parse()`; use with `sample()` / `stream()` and parse `response.content` yourself |

## Notes

- With supported schema features, the response is guaranteed to match your schema.
- The second way to get structured output is tool calling: models always generate tool-call arguments that strictly conform to the tool's input JSON Schema (`strict` is implicitly always `true`).
- `chat.parse(Model)` returns `(Response, Model)` and parses automatically; `response_format` + `sample()` / `stream()` returns a `Response` with a JSON string you parse manually (for example `Invoice.model_validate_json(response.content)`), and is the choice for streaming structured output (chunks progressively build the JSON string).
- The invoice example's system prompt is `Given a raw invoice, carefully analyze the text and extract the invoice data into JSON format.`; the invoice fields are vendor name and address, invoice number and date, line items (description, quantity, unit price), total amount, and currency.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs (retrieved 2026-12-07)

## Related

- [JSON schema support](./json-schema-support.md)
- [Structured outputs with tools](./structured-outputs-with-tools.md)
