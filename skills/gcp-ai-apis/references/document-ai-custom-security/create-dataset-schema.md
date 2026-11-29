---
source: https://docs.cloud.google.com/document-ai/docs/create-dataset
---

# Define a Processor Schema (dataset schema)

After you create a dataset, you can define a processor schema either before or after you import documents. The processor's `schema` defines the labels, such as name and address, to extract from your documents. In the console, select **Edit Schema**, create, edit, enable, and disable labels, then select **Save**. Through the `v1beta3` API, the schema is the `DatasetSchema` singleton resource, which is automatically created when you create a dataset resource.

## Signature / Usage

Replacements: `LOCATION` (your processor location), `PROJECT_ID`, `PROCESSOR_ID` (the ID of your custom processor).

### Get the schema (`dataset.getDatasetSchema`)

```text
GET https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset/datasetSchema
```

Adapted (not in the official docs): the source's command used `-X POST`, a `Content-Type` header and `-d @request.json`; `getDatasetSchema` is a `GET` without a request body, so the method is `GET` and those two lines are removed.

```bash
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset/datasetSchema"
```

The response is a `DatasetSchema` with `name` (`projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset/datasetSchema`) and `documentSchema.entityTypes[]`; in the source sample each entity type has `name`, `baseTypes` (`"document"`), `properties[]` (`name`, `valueType`, `occurrenceType`, `propertyMetadata`) and `entityTypeMetadata`.

### Update the schema (`dataset.updateDatasetSchema`)

This example updates the dataset schema to have one label. If you want to add a new label, not delete or update existing labels, call `getDatasetSchema` first and make appropriate changes in its response.

Additional replacements: `LABEL_NAME` (the label name which you want to add), `LABEL_DESCRIPTION` (describe what the label represents), `DATA_TYPE` (the type of the label: string, number, currency, money, datetime, address, boolean), `OCCURRENCE_TYPE` (the number of times this label is expected; an `OccurrenceType` of the processor version resource). `$SCHEMA_NAME` and the other placeholders are written without quotes in the source, so the body is shown as `text`; replace them with JSON strings.

```text
PATCH https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset/datasetSchema
```

Adapted (not in the official docs): removed the trailing comma after the single `properties` entry.

```text
{
    "document_schema": {
        "entityTypes": [
            {
                "name": $SCHEMA_NAME,
                "baseTypes": [
                "document"
                ],
                "properties": [
                {
                    "name": LABEL_NAME,
                    "description": LABEL_DESCRIPTION,
                    "valueType": DATA_TYPE,
                    "occurrenceType": OCCURRENCE_TYPE,
                    "propertyMetadata": {}
                }
                ],
                "entityTypeMetadata": {}
            }
        ]
    }
}
```

Save the request body in `request.json`, then:

Adapted (not in the official docs): the source's command used `-X POST`; `updateDatasetSchema` is a `PATCH`, as the source's own HTTP method line says.

```bash
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
-d @request.json \
"https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset/datasetSchema"
```

## Options / Props

### Data type

- `Plain text`: a string value.
- `Number`: a number - integer or floating point.
- `Money`: a monetary value amount. When labeling, don't include the currency symbol. When the entity is extracted, it is normalized to `google.type.Money`.
- `Currency`: a currency symbol.
- `Datetime`: a date or time value. When the entity is extracted, it is normalized to the `ISO 8601` text format.
- `Address` - a location address. When the entity is extracted, it is normalized and enriched with EKG.
- `Checkbox` - a `true` or `false` boolean value.
- `Signature` - a `true` or `false` boolean value in `normalized_value.signature_value` that indicates if a Signature is present. It supports the `derive` methods.
- `mention_text` - a `Detected` or an empty `""` boolean value in `has_signed` that indicates if a Signature is present. It supports the `derive` methods.
- `normalized_value.text` - a `Detected` or an empty `""` boolean value in `has_signed` that indicates if a Signature is present. It supports the `derive` methods.
- `normalized_value.boolean_value` isn't populated.

### Method

- When the entity is `extracted`, it has the `textAnchor`, `type`, `mentionText`, and `pageAnchor` fields populated.
- When the entity is `derived`, the derived values may not be present in the document text. It doesn't have the `textAnchor` and `pageAnchor.pageRefs[].bounding_poly` fields populated.

### Occurrence

Choose `REQUIRED` if an entity is expected to always appear in documents of a given type. Choose `OPTIONAL` if there is no such expectation. Choose `ONCE` if an entity is expected to have one *value*, even if the same value appears multiple times in the same document. Choose `MULTIPLE` if an entity is expected to have multiple values.

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/create-dataset (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0). This page holds the "Define processor schema" part of that source page; the dataset and import part is on the create dataset page.
- Corrected from the official docs: the update body closed the property with `},` before `],`; the get command was `curl -X POST` with `-H "Content-Type: application/json; charset=utf-8"` and `-d @request.json`, and the update command was `curl -X POST`. In the `documentai` `v1beta3` Discovery document, `getDatasetSchema` is `GET v1beta3/{+name}` and `updateDatasetSchema` is `PATCH v1beta3/{+name}`.
- Omitted: the source's sample response JSON for `getDatasetSchema` (it uses unquoted `$SCHEMA_NAME`-style placeholders and a trailing comma); its fields are summarized above.
- For the custom extractor, a maximum of 150 unique labels are supported.
- Notes on schema label management: once a schema label is created, its name cannot be edited; a schema label can only be edited or deleted when there are no trained processor versions, and only data type and occurrence type can be edited; disabling a label also does not affect prediction (the processor version extracts all labels that were active at the time of training).
- Schema entities with type `Signature` can only have a `derive` method. The `extract` and `derive` methods can only be defined at the leaf field.
- The `Signature`, `mention_text` and `normalized_value.text` bullets are copied as written; the source lists `mention_text` and `normalized_value.text` as data type entries with a `has_signed` value.
- Parent and child labels (also known as tabular entities) label data in a table; for example the parent label `line-item` defines a row. In **Edit schema**, select **Create Label**, select **This is a parent label**; the parent label must have an occurrence of either `optional_multiple` or `require_multiple` so that it can be repeated to capture all the rows. Then select **Add Child Label** next to it for each child. Parent-child labels are a preview feature and are only supported for tables. The source says "Nesting depth is limited to 1, meaning that child entities cannot contain other child entities." (see the source inconsistency note below).
- Source inconsistency: the parent-child nesting limit is stated differently on three source pages, and the create dataset and evaluate pages do not say which model types their limit applies to: the create dataset page says "Nesting depth is limited to 1, meaning that child entities cannot contain other child entities."; the evaluate page says "Parent / child entities are a Preview feature and only supported for tables with one layer of nesting."; the label documents page says "Parent-child entities are supported for tables with up to three layers of nesting. Foundation models support three tiers of fields (grandparent, parent, child), so child entities can have one level of children." The generative AI page's "Three-level nesting" section says "Custom Extractor now provides three levels of nesting." and its note says "Three levels of nesting is only supported if using generative AI ("Foundation") model types within the Custom Extractor. Extract, classify, and splitting models only support two levels of nesting."; it determines the model type from the `ProcessorVersion` `modelType` field in v1beta3 (in the `documentai` `v1beta3` Discovery document, `GoogleCloudDocumentaiV1beta3ProcessorVersion.modelType` has the values `MODEL_TYPE_UNSPECIFIED`, `MODEL_TYPE_GENERATIVE` and `MODEL_TYPE_CUSTOM`). The custom classifier page says "Labels are flat and don't support child entities." The release notes for February 29, 2024 say "The Custom Extractor supports three levels of nesting so you can easily extract structured data from complex documents and tables". The create dataset and evaluate pages do not name a model type for their limit; their sentences are quoted as written.
- Source: https://docs.cloud.google.com/document-ai/docs/ce-with-genai#three-level_nesting (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/document-ai/docs/custom-classifier (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/document-ai/docs/release-notes (retrieved 2026-11-28)
- Create schema labels from labeled documents: import pre-labeled `Document` JSON files; newly added schema labels are added to the Schema Editor while the import is in progress. Select **Edit Schema** to verify or change their data type and occurrence type, then select them and select **Enable**.

## Related

- [create-dataset.md](./create-dataset.md)
- [label-documents.md](./label-documents.md)
- [custom-extractor-overview.md](./custom-extractor-overview.md)
