---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/redacting-sensitive-data
---

# Redact sensitive data from text

Sensitive Data Protection can redact or obfuscate sensitive data from a string of text through the `projects.content.deidentify` API. The example replaces each finding with its infoType.

## Signature / Usage

### Python

```python
from typing import List

import google.cloud.dlp


def deidentify_with_replace_infotype(
    project: str, item: str, info_types: List[str]
) -> None:
    """Uses the Data Loss Prevention API to deidentify sensitive data in a
    string by replacing it with the info type.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        item: The string to deidentify (will be treated as text).
        info_types: A list of strings representing info types to look for.
            A full list of info type categories can be fetched from the API.
    Returns:
        None; the response from the API is printed to the terminal.
    """

    # Instantiate a client
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Convert the project id into a full resource id.
    parent = f"projects/{project}/locations/global"

    # Construct inspect configuration dictionary
    inspect_config = {"info_types": [{"name": info_type} for info_type in info_types]}

    # Construct deidentify configuration dictionary
    deidentify_config = {
        "info_type_transformations": {
            "transformations": [
                {"primitive_transformation": {"replace_with_info_type_config": {}}}
            ]
        }
    }

    # Call the API
    response = dlp.deidentify_content(
        request={
            "parent": parent,
            "deidentify_config": deidentify_config,
            "inspect_config": inspect_config,
            "item": {"value": item},
        }
    )

    # Print out the results.
    print(response.item.value)
```

### REST

URL (replace `[PROJECT_ID]`):

```text
https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/content:deidentify
```

Adapted (not in the official docs): removed the trailing comma after the `"value"` string (invalid JSON), and wrapped the single `inspectConfig.infoTypes` object in `[ ]` because the dlp v2 Discovery document defines `infoTypes` as an array; nothing else changed.

```json
{
  "item": {
     "value":"My email is test@example.com"
   },
   "deidentifyConfig": {
     "infoTypeTransformations":{
          "transformations": [
            {
              "primitiveTransformation": {
                "replaceWithInfoTypeConfig": {}
              }
            }
          ]
        }
    },
    "inspectConfig": {
      "infoTypes": [
        {
          "name": "EMAIL_ADDRESS"
        }
      ]
    }
}
```

## Notes

- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/redacting-sensitive-data (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- `projects.content.deidentify` takes as arguments a string of text; placeholder text that will replace any sensitive data detected (in this example, the data is replaced with its corresponding infoType); and a list of one or more infoTypes that you want to redact. It returns the string with any sensitive data replaced by the chosen placeholder; in the source's JSON output (not reproduced), the value becomes `My email is [EMAIL_ADDRESS]`.
- To specify the processing location, call `projects.locations.content.deidentify` instead (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.locations.content/deidentify); see "Specifying processing locations".
- Corrected from the official docs: the REST input writes `"value":"My email is test@example.com",` (trailing comma before the closing `}` of `item`) and `"infoTypes": {` with a single `"name": "EMAIL_ADDRESS"` object; `infoTypes` is an array in the dlp v2 Discovery document. The source shows the request body as an unfenced indented block.
- Redaction is one form of de-identification. The sample text is as in the source.
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`. The code requires that you first set up a Sensitive Data Protection client; sending JSON to the REST endpoints does not require a client library.
- The source also shows C#, Go, Java, Node.js and PHP samples and the JSON output (omitted).
- This page is about text content, not Cloud Storage files; for files see the Cloud Storage pages in this category.

## Related

- [concepts-deidentify-storage.md](./concepts-deidentify-storage.md)
- [deidentify-storage.md](./deidentify-storage.md)
