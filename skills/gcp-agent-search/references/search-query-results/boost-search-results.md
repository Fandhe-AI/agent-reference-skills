---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results
---

# Boost Search Results

Specify `boostSpec` in a `servingConfigs.search` request to promote or demote documents that satisfy a condition, by custom numerical attributes, or by freshness. Applies to media search apps and custom search apps with structured, unstructured and website data; not applicable to healthcare search apps. A boost specification in a search request is different from a boost control attached to a serving config.

## Signature / Usage

In the Discovery document (`discoveryengine.v1`), `boostSpec.conditionBoostSpecs` is an array of condition boost specifications (maximum 20) and `condition` is a string. The source writes `conditionBoostSpecs` as a single object in every example.

### Boost with a fixed condition

Adapted (not in the official docs): `conditionBoostSpecs` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `boostSpec.conditionBoostSpecs` (the official example passes a single object). Placeholders (`BOOST_CONDITION`, `BOOST_VALUE`) are shown as `text`, not valid JSON.

```text
{
  "boostSpec": {
    "conditionBoostSpecs": [
      {
        "condition": "BOOST_CONDITION",
        "boost": BOOST_VALUE
      }
    ]
  }
}
```

Example: boost hotels with `star_rating` of 3.0 or higher by 0.7.

Adapted (not in the official docs): `conditionBoostSpecs` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `boostSpec.conditionBoostSpecs` (the official example passes a single object).

```json
{
  "boostSpec": {
    "conditionBoostSpecs": [
      {
        "condition": "star_rating>=3.0",
        "boost": 0.7
      }
    ]
  }
}
```

### Boost using custom numerical attributes (piecewise linear)

Adapted (not in the official docs): `conditionBoostSpecs` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `boostSpec.conditionBoostSpecs` (the official example passes a single object).

```text
{
  "boostSpec": {
    "conditionBoostSpecs": [
      {
        "condition": "BOOST_CONDITION",
        "boostControlSpec": {
          "attributeType": "NUMERICAL",
          "interpolationType": "LINEAR",
          "fieldName": "CUSTOM_ATTRIBUTE_FIELD_NAME",
          "controlPoints": [
            {
              "attributeValue": "CUSTOM_ATTRIBUTE_VALUE_1",
              "boostAmount": BOOST_AMOUNT_1
            },
            {
              "attributeValue": "CUSTOM_ATTRIBUTE_VALUE_2",
              "boostAmount": BOOST_AMOUNT_2
            }
          ]
        }
      }
    ]
  }
}
```

Example: boost hotel results in proportion to star rating.

Adapted (not in the official docs): `conditionBoostSpecs` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `boostSpec.conditionBoostSpecs` (the official example passes a single object).

```json
{
  "boostSpec": {
    "conditionBoostSpecs": [
      {
        "condition": "star_rating >= 3.0",
        "boostControlSpec": {
          "attributeType": "NUMERICAL",
          "interpolationType": "LINEAR",
          "fieldName": "star_rating",
          "controlPoints": [
            {
              "attributeValue": "3.5",
              "boostAmount": 0.25
            },
            {
              "attributeValue": "4.0",
              "boostAmount": 0.30
            },
            {
              "attributeValue": "4.5",
              "boostAmount": 0.32
            }
          ]
        }
      }
    ]
  }
}
```

### Boost according to freshness

Adapted (not in the official docs): `conditionBoostSpecs` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `boostSpec.conditionBoostSpecs` (the official example passes a single object).

```text
{
  "boostSpec": {
    "conditionBoostSpecs": [
      {
        "condition": "BOOST_CONDITION",
        "boostControlSpec": {
          "fieldName": "DATETIME_FIELD_NAME",
          "attributeType": "FRESHNESS",
          "interpolationType": "LINEAR",
          "controlPoints": [
            {
              "attributeValue": "DURATION_VALUE_1",
              "boostAmount": BOOST_AMOUNT_1
            },
            {
              "attributeValue": "DURATION_VALUE_2",
              "boostAmount": BOOST_AMOUNT_2
            }
          ]
        }
      }
    ]
  }
}
```

## Options / Props

### Parameters

| Name | Description |
|---|---|
| `BOOST_CONDITION` | A text filter expression selecting the documents to boost. The filter must evaluate to a boolean value. |
| `BOOST_VALUE` | Floating point number in the range \[-1,1\]. Negative demotes results (lower down), positive promotes results (higher up). |
| `CUSTOM_ATTRIBUTE_FIELD_NAME` | Field name of the custom numerical attribute whose value decides the boost amount. |
| `CUSTOM_ATTRIBUTE_VALUE` | Numerical value of the custom attribute for a control point, as a string, for example `"3.3"` or `"12"`. |
| `DATETIME_FIELD_NAME` | Field name of a custom `DATETIME` attribute, or a predefined Google-inferred attribute such as `datePublished`. |
| `DURATION_VALUE` | `dayTimeDuration` in ISO 8601 pattern `[nD][T[nH][nM][nS]]` (the source: "The duration value must be specified according to the ISO 8601 format in the pattern `[nD][T[nH][nM][nS]]`."; not in the official docs: the source calls it ISO 8601, but the form shown, such as `60D` or `2DT12H`, is the product guide's freshness boost notation rather than a standard ISO 8601 duration string, so don't pass it to or from a standard duration parser without checking; the source doesn't describe converting from standard durations): the duration between the search time and the document's datetime attribute. `60D` is January 1 to March 1, 2024 (31 days of January plus 29 days of February in the leap year 2024; the source writes `59D`, see Notes); `2DT12H` is two and a half days. |
| `BOOST_AMOUNT` | Floating point number in the range \[-1,1\] mapped to a control point. |

### Boost amount by custom numerical attribute value

| Attribute value | Boost amount |
|---|---|
| Less than the first control point | Is equal to the boost amount of the first control point |
| Equal to control point | Is equal to the mapped boost amount |
| Between control points | Is calculated by linear interpolation |
| Greater than the last control point | Is equal to the boost amount of the last control point |

### Boost amount by freshness duration value

| Duration value | Boost amount |
|---|---|
| Less than the first control point | Is equal to the boost amount of the first control point |
| Equal to a given control point | Is equal to the mapped boost amount |
| Between control points | Is calculated by linear interpolation |
| Greater than the last control point | Is equal to the boost amount of the last control point |

### Numerical example result

| Star rating | Boost amount |
|---|---|
| 3.0 or higher and less than or equal to 3.5 (ratings below 3.0 don't meet the condition `star_rating >= 3.0`, so they are not boosted) | 0.25 |
| between 3.5 and 4.0 | between 0.25 and 0.30, calculated using linear interpolation |
| equal to 4.0 | 0.30 |
| between 4.0 and 4.5 | between 0.30 and 0.32, calculated using linear interpolation |
| greater than or equal to 4.5 | 0.32 |

### Freshness example result (control points 7D 0.40, 30D 0.37, 60D 0.32, 90D 0)

| Freshness | Boost amount |
|---|---|
| less than or equal to 7 days | 0.40 |
| between 7 and 30 days | between 0.40 and 0.37, calculated using linear interpolation |
| equal to 30 days | 0.37 |
| between 30 and 60 days | between 0.37 and 0.32, calculated using linear interpolation |
| equal to 60 days | 0.32 |
| between 60 and 90 days | between 0.32 and 0.0, calculated using linear interpolation |
| greater than or equal to 90 days | 0.0 |

## Notes

- Boost amount adjustment: the boost condition significantly affects ranking, so calibrate it. Google recommends starting with a low, precise boost amount such as 0.1 or less and adjusting it from the search output.
- With a relevance filter, results are first filtered by relevance and then boosted. In the source example (relevance filter `LOW`, boosts of 0.7 and 0.6), the lowest-relevance document is filtered out and less relevant but fresher documents (E, D) outrank more relevant older ones (A, B); starting at 0.1 or less might fetch more relevant results on top.
- Google-inferred page dates for website data stores: `datePublished` and `dateModified` are indexed automatically and can be used in `fieldName` without adding them to the schema. They are inferred on a best-effort basis, populated only when Google has high confidence, and nullable when missing; Google recommends the domain owner updates them and that you manually refresh the website data store afterwards.
- The source's two freshness examples (custom date `publication_date` and Google-inferred `dateModified`) use `"condition": true` (a boolean), but `condition` is a string in the Discovery document; they are left out rather than guessed. The source also says to set `fieldName` to `pageModified` in prose while its example uses `dateModified`.
- Corrected from the official docs: the source writes `"conditionBoostSpecs": { ... }`; `conditionBoostSpecs` is rewritten to the array form that the Discovery document (`discoveryengine.v1`) defines for `boostSpec.conditionBoostSpecs` (the official example passes a single object).
- The source links the `boostSpec` and `servingConfigs.search` reference to the `v1beta` REST pages; the REST `v1` search method also defines `boostSpec`.
- Corrected from the official docs: the source says "the duration between January 1, 2024 and March 1, 2024 can be expressed as `59D`"; 2024 is a leap year, so the duration is 31 + 29 = 60 days, and the page writes `60D`.
- Corrected from the official docs: the source's result table gives 0.25 for a star rating "less than or equal to 3.5", while its boost spec applies only to `star_rating >= 3.0`; the row says 3.0 or higher and less than or equal to 3.5.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)

## Related

- [preview-search-results.md](./preview-search-results.md)
- [filter-search-metadata.md](./filter-search-metadata.md)
