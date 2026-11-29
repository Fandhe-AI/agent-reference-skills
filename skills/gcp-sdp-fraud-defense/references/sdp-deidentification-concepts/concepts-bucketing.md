---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-bucketing
---

# Generalization and bucketing

Generalization abstracts a distinguishing value into a more general, less distinguishing one, preserving data utility while reducing identifiability. Bucketing, one supported generalization technique, groups records into buckets so that values with too few participants are obscured. How much generalization is needed can be measured with Sensitive Data Protection's risk analysis.

## Signature / Usage

### Scenario 1: bucket satisfaction scores (Python)

Scores range from 0 to 100; bucket them as 0-25 "Low", 26-75 "Medium", 76-100 "High". Send this configuration in a `content.deidentify` request (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/deidentify).

```python
import google.cloud.dlp


def deidentify_table_primitive_bucketing(
    project: str,
) -> None:
    """Uses the Data Loss Prevention API to de-identify sensitive data in
    a table by replacing them with generalized bucket labels.
    Args:
        project: The Google Cloud project id to use as a parent resource.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Convert the project id into a full resource id.
    parent = f"projects/{project}/locations/global"

    # Dictionary representing table to de-identify.
    # The table can also be taken as input to the function.
    table_to_deid = {
        "header": ["age", "patient", "happiness_score"],
        "rows": [
            ["101", "Charles Dickens", "95"],
            ["22", "Jane Austen", "21"],
            ["90", "Mark Twain", "75"],
        ],
    }

    # Construct the `table`. For more details on the table schema, please see
    # https://cloud.google.com/dlp/docs/reference/rest/v2/ContentItem#Table
    headers = [{"name": val} for val in table_to_deid["header"]]
    rows = []
    for row in table_to_deid["rows"]:
        rows.append({"values": [{"string_value": cell_val} for cell_val in row]})

    table = {"headers": headers, "rows": rows}

    # Construct the `item` for table to de-identify.
    item = {"table": table}

    # Construct generalised bucket configuration.
    buckets_config = [
        {
            "min_": {"integer_value": 0},
            "max_": {"integer_value": 25},
            "replacement_value": {"string_value": "Low"},
        },
        {
            "min_": {"integer_value": 25},
            "max_": {"integer_value": 75},
            "replacement_value": {"string_value": "Medium"},
        },
        {
            "min_": {"integer_value": 75},
            "max_": {"integer_value": 100},
            "replacement_value": {"string_value": "High"},
        },
    ]

    # Construct de-identify configuration that groups values in a table field and replace those with bucket labels.
    deidentify_config = {
        "record_transformations": {
            "field_transformations": [
                {
                    "fields": [{"name": "happiness_score"}],
                    "primitive_transformation": {
                        "bucketing_config": {"buckets": buckets_config}
                    },
                }
            ]
        }
    }

    # Call the API to deidentify table data through primitive bucketing.
    response = dlp.deidentify_content(
        request={
            "parent": parent,
            "deidentify_config": deidentify_config,
            "item": item,
        }
    )

    # Print the results.
    print(f"Table after de-identification: {response.item.table}")
```

## Notes

- Scenario 1 (numerical): satisfaction scores range from 0 to 100; most users pick 0, 25, 50, 75 or 100, but five users picked 95 and just one picked 92. Instead of keeping the raw data or removing the outlier rows, generalize the values into groups so that no group has too few participants; depending on how the data is used, this could help prevent re-identification.
- Scenario 2 (strings or enumerated values): job titles such as CEO or distinguished engineer can be linked to one person or a small group; generalize and bucket them into job title families, for example "Senior Engineer," "Junior Engineer," and "Distinguished Engineer" become "Engineer."
- Other scenarios: bucketing can also be used on unstructured data as long as the value can be classified with a predefined or custom infoType, for example classify dates and bucket them into year ranges, or classify names and bucket them into groups based on the first letter (A-M, N-Z).
- API objects: `BucketingConfig` buckets values based on custom ranges; `FixedSizeBucketingConfig` buckets values based on fixed size ranges (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates#DeidentifyTemplate.BucketingConfig).
- Source inconsistency: the prose and the REST example use 0-25 / 26-75 / 76-100, while the client-library code uses bounds that share their edges (the second bucket has `min` 25 and the third has `min` 75). In the DLP v2 Discovery document, the lower bound `Bucket.min` is inclusive and the upper bound `Bucket.max` is exclusive. The code samples also differ in the first bucket label ("Low" in Python, Node.js and C#; "low" in Go and Java; "LOW" in PHP).
- The source also shows C#, Go, Java, Node.js and PHP samples of the same scenario, and a REST fragment of the `primitiveTransformation` / `bucketingConfig` JSON with `...` elisions (left out here for size; the Python sample shows the same configuration).
- Common use cases listed in the source: obfuscate numerical outliers in analytical datasets, preserve statistical utility in demographic research, reduce quasi-identifier distinctness for k-anonymity, sanitize external reporting datasets.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-bucketing (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-date-shifting.md](./concepts-date-shifting.md)
- [pseudonymization.md](./pseudonymization.md)
