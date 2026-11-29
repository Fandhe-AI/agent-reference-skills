---
source: https://docs.cloud.google.com/vision-ai/docs/warehouse-searchconfig-and-hypernyms
---

# Vision Warehouse search config and search hypernym

Vision Warehouse lets you customize search through search config (search criteria and search facet behavior) and search hypernym (how queries match smart search string annotations). The source gives four search config use cases and one hypernym example, all as protobuf text.

## Signature / Usage

### Use case 1: one-to-many criteria

A customized search criteria that maps to multiple existing data schemas. Searching "Mike" under criteria "person" expands "person" to "player", "coach" and "cheerleader" and searches all three data schemas.

```protobuf
{
  name: "projects/$PROJECT_NUMBER/locations/$LOCATION_ID/corpora/$CORPUS_ID/searchConfigs/person"
  search_criteria_property {
    mapped_fields: "player"
    mapped_fields: "coach"
    mapped_fields: "cheerleader"
  }
}
```

### Use case 2: one-to-one facet

Enable the search facet for an existing data schema by creating one search config on it. Users searching under "location" can then select bucket values such as "Tokyo" or "London". The search config ID, `facet_property.mapped_field` and the data schema ID all need to be the same string, here "location".

```protobuf
{
  name: "projects/$PROJECT_NUMBER/locations/$LOCATION_ID/corpora/$CORPUS_ID/searchConfigs/location"
  facet_property {
    mapped_fields: "location",
    display_name: "A customized name for UI",
    result_size: 5,
    bucket_type: FACET_BUCKET_TYPE_VALUE
  }
}
```

### Use case 3: one-to-many criteria and facet

A customized criteria plus a facet at the same time. All bucket values from "city", "state" and "province" are returned together. `mapped_fields` of `search_criteria_property` and `facet_property` must be identical and must be the IDs of existing data schemas.

```protobuf
{
  name: "projects/$PROJECT_NUMBER/locations/$LOCATION_ID/corpora/$CORPUS_ID/searchConfigs/location"
  search_criteria_property {
    mapped_fields: "city"
    mapped_fields: "state"
    mapped_fields: "province"
  }   
  facet_property {
    mapped_fields: "city"    
    mapped_fields: "state"
    mapped_fields: "province"
    display_name: "places"
    result_size: 5,
    bucket_type: FACET_BUCKET_TYPE_VALUE
  }
}
```

### Use case 4: range-based facet

For use cases 2 and 3, the bucket type can be range-based; each bucket covers a continuous span and additional settings configure the span. Range facets are available for integers and dates. This config enables the facet on "inventory-count" with buckets \[-inf, 0), \[0, 10), \[10, 20), \[20, 30), \[30, inf).

```protobuf
{
  name: "projects/$PROJECT_NUMBER/locations/$LOCATION_ID/corpora/$CORPUS_ID/searchConfigs/inventory-count"
  facet_property {
  mapped_fields: "inventory-count"
  display_name: "Inventory Count"
  result_size: 5
  bucket_type:FACET_BUCKET_TYPE_FIXED_RANGE
  fixed_range_bucket_spec {
    bucket_start {
      integer_value: 0
    }
    bucket_granularity {
      integer_value: 10
    }
    bucket_count: 5
    }
  }
}
```

### Search hypernym

A search hypernym maps one hypernym to multiple hyponyms. Searching "vehicle" in a global search query or under smart search string criteria also matches results annotated with "sedan", "truck" and "suv", as well as "vehicle".

```protobuf
{
  name: "projects/$PROJECT_NUMBER/locations/$LOCATION_ID/corpora/$CORPUS_ID/searchHypernyms/car-hypernym"
  hypernym: "vehicle"
  hyponyms: "sedan"
  hyponyms: "truck"
  hyponyms: "suv"
}
```

## Options / Props

### Search config availability

| Warehouse | Availability |
|-----------|--------------|
| Streaming Video Warehouse | All four use cases are enabled. |
| Batch Video Warehouse | Search criteria is enabled; search facet is not enabled. |
| Image Warehouse | Search config is not available. |

### Search hypernym availability

| Warehouse | Availability |
|-----------|--------------|
| Streaming Warehouse | Enabled for global search query and smart search criteria string query. |
| VoD Warehouse | Enabled for smart search criteria string query. |
| Image Warehouse | Not available. |

### Range facet types

| Type | Description |
|------|-------------|
| Fixed range | Each bucket is the same size. |
| Custom range | Programmable bucket sizes, for example logarithmic. |
| Date range | Fixed bucket granularities of DAY, MONTH, and YEAR (only applicable for date range facets). |

## Notes

- The snippets are protobuf text copied as written (including the source's inconsistent indentation and trailing commas); the source does not show how to submit them through the REST API.
- The source also shows a date range facet on "film-date" with a DAY granularity (`bucket_type: FACET_BUCKET_TYPE_DATETIME` with `datetime_bucket_spec { granularity: DAY }`); that example is left out for length.
- The use case 2 text names `facet_property.mapped_field` (singular) while the snippet uses `mapped_fields`; both are copied as written.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/warehouse-searchconfig-and-hypernyms (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [warehouse-overview.md](./warehouse-overview.md)
- [create-manage-streaming-warehouse.md](./create-manage-streaming-warehouse.md)
- [image-warehouse-search.md](./image-warehouse-search.md)
