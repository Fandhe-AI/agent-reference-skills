---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/04_structured_output.ipynb
---

# Structured output

`response_format` with a JSON schema constrains the reply to that shape.

## Signature / Usage

```python
schema = {
    "type": "json_schema",
    "json_schema": {
        "name": "product",
        "schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "price_usd": {"type": "number"},
                "in_stock": {"type": "boolean"},
            },
            "required": ["name", "price_usd", "in_stock"],
            "additionalProperties": False,
        },
    },
}
```

```python
response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {
            "role": "user",
            "content": (
                "Describe the Keychron K2 in one sentence, then give its specs as JSON "
                "with keys name, price_usd, and in_stock."
            ),
        }
    ],
    response_format=schema,
)

data = json.loads(response.choices[0].message.content)
print(data)
```

Pydantic models work through `parse()`:

```python
class Product(BaseModel):
    name: str
    price_usd: float
    in_stock: bool


completion = client.beta.chat.completions.parse(
    model="muse-spark-1.3",
    messages=[
        {"role": "user", "content": "Product: Logitech MX Master 3S, $99, sold out."}
    ],
    response_format=Product,
)

product = completion.choices[0].message.parsed
print(type(product).__name__, "->", product)
print("in_stock:", product.in_stock)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `response_format.type` | `"json_schema"` |
| `response_format.json_schema` | `name` and `schema` |
| `additionalProperties`, `required`, `enum` | Lock the shape |
| `client.beta.chat.completions.parse()` | Takes a Pydantic model; returns `message.parsed` |

## Notes

- Recursive schemas (a self-referencing `$ref`) return `HTTP 400` on both endpoints.
- On the Responses API the parameter is `text.format`; sending `response_format` there returns `HTTP 400`. A `json_object` example is in [Document input](../files/document-input.md).
- The notebook says constrained decoding guarantees conformance. Still validate values before acting on them.
- `client`, `json`, and Pydantic's `BaseModel` are set up outside the excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/04_structured_output.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Plan with a JSON schema](../../samples/plan-with-json-schema.md)
- [Tool calling](./tool-calling.md)
