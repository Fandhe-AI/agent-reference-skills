---
source: https://docs.grok.com/developers/files/collections/metadata
---

# Metadata filters (AIP-160)

Use the `filter` parameter on document search to restrict results by metadata values, using AIP-160 filter syntax.

## Signature / Usage

```bash
curl -X POST "https://api.x.ai/v1/documents/search" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "revenue growth",
    "source": { "collection_ids": ["collection_xxx"] },
    "filter": "author=\"Sandra Kim\" AND year>=2020"
  }'
```

### Basic examples

```bash
# Equality (double or single quotes for strings with spaces)
author="Sandra Kim"
author='Sandra Kim'

# Equality (no quotes needed for simple values)
year=2024
status=active

# Not equal
status!="archived"
status!='archived'
```

### Comparison operators

```bash
# Numeric comparisons
year>=2020
year>2019
score<=0.95
price<100

# Combined comparisons (range)
year>=2020 AND year<=2024
```

### Logical operators

```bash
# AND - both conditions must match
author="Sandra Kim" AND year=2024

# OR - either condition matches
status="pending" OR status="in_progress"

# Combined (OR has higher precedence than AND)
department="Engineering" AND status="active" OR status="pending"

# Use parentheses for clarity
department="Engineering" AND (status="active" OR status="pending")
```

### Complex examples

```bash
# Multiple conditions
author="Sandra Kim" AND year>=2020 AND status!="draft"

# Nested logic with parentheses
(author="Sandra Kim" OR author="John Doe") AND year>=2020

# Multiple fields with mixed operators
category="finance" AND (year=2023 OR year=2024) AND status!="archived"
```

## Options / Props

### Supported filter operators

| Operator | Example | Description |
|----------|---------|-------------|
| `=` | `author="Jane"` | Equals |
| `!=` | `status!="draft"` | Not equals |
| `<`, `>`, `<=`, `>=` | `year>=2020` | Numeric/lexical comparison |
| `AND` | `a="x" AND b="y"` | Both conditions must match |
| `OR` | `a="x" OR a="y"` | Either condition matches |

### Quick reference

| Use Case | Filter String |
|----------|---------------|
| Exact match | `author="Sandra Kim"` |
| Numeric comparison | `year>=2020` |
| Not equal | `status!="archived"` |
| Multiple conditions | `author="Sandra Kim" AND year=2024` |
| Either condition | `status="pending" OR status="draft"` |
| Grouped logic | `(status="active" OR status="pending") AND year>=2020` |
| Complex filter | `category="finance" AND year>=2020 AND status!="archived"` |

## Notes

- `AND` has higher precedence than `OR`, so `a="x" OR b="y" AND c="z"` is evaluated as `a="x" OR (b="y" AND c="z")`. Use parentheses to make grouping explicit.
- Source page inconsistency: the example comment "Combined (OR has higher precedence than AND)" in the Logical operators snippet contradicts the precedence statement above; the source is kept verbatim, and the explicit statement (`AND` binds tighter) is the documented rule. Use parentheses to avoid ambiguity.
- Wildcard matching (e.g., `author="E*"`) is not supported. All string comparisons are exact matches.
- Filtering on fields that do not exist in your documents returns no results. Check that field names match the collection's `field_definitions`.
- Source: https://docs.grok.com/developers/files/collections/metadata (retrieved 2026-12-07)

## Related

- [metadata-fields.md](./metadata-fields.md)
- [search-collection-documents.md](./search-collection-documents.md)
