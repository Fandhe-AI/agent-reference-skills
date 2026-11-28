---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-text
---

# Inspecting Text for Sensitive Data

Sensitive Data Protection can detect and classify sensitive data within text content. Given text input, the DLP API returns details about any infoTypes found in the text, a likelihood value, and offset information. This page shows how to inspect a text string with the DLP API; the source's best practices are summarized in Notes.

## Signature / Usage

### Inspect a string (Python)

The code requires that you first set up a Sensitive Data Protection client (Application Default Credentials). Sending JSON to the REST endpoints does not require a client library.

```python
from typing import List

import google.cloud.dlp


def inspect_string(
    project: str,
    content_string: str,
    info_types: List[str],
    custom_dictionaries: List[str] = None,
    custom_regexes: List[str] = None,
    min_likelihood: str = None,
    max_findings: str = None,
    include_quote: bool = True,
) -> None:
    """Uses the Data Loss Prevention API to analyze strings for protected data.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        content_string: The string to inspect.
        info_types: A list of strings representing info types to look for.
            A full list of info type categories can be fetched from the API.
        min_likelihood: A string representing the minimum likelihood threshold
            that constitutes a match. One of: 'LIKELIHOOD_UNSPECIFIED',
            'VERY_UNLIKELY', 'UNLIKELY', 'POSSIBLE', 'LIKELY', 'VERY_LIKELY'.
        max_findings: The maximum number of findings to report; 0 = no maximum.
        include_quote: Boolean for whether to display a quote of the detected
            information in the results.
    Returns:
        None; the response from the API is printed to the terminal.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Prepare info_types by converting the list of strings into a list of
    # dictionaries (protos are also accepted).
    info_types = [{"name": info_type} for info_type in info_types]

    # Prepare custom_info_types by parsing the dictionary word lists and
    # regex patterns.
    if custom_dictionaries is None:
        custom_dictionaries = []
    dictionaries = [
        {
            "info_type": {"name": f"CUSTOM_DICTIONARY_{i}"},
            "dictionary": {"word_list": {"words": custom_dict.split(",")}},
        }
        for i, custom_dict in enumerate(custom_dictionaries)
    ]
    if custom_regexes is None:
        custom_regexes = []
    regexes = [
        {
            "info_type": {"name": f"CUSTOM_REGEX_{i}"},
            "regex": {"pattern": custom_regex},
        }
        for i, custom_regex in enumerate(custom_regexes)
    ]
    custom_info_types = dictionaries + regexes

    # Construct the configuration dictionary. Keys which are None may
    # optionally be omitted entirely.
    inspect_config = {
        "info_types": info_types,
        "custom_info_types": custom_info_types,
        "min_likelihood": min_likelihood,
        "include_quote": include_quote,
        "limits": {"max_findings_per_request": max_findings},
    }

    # Construct the `item`.
    item = {"value": content_string}

    # Convert the project id into a full resource id.
    parent = f"projects/{project}"

    # Call the API.
    response = dlp.inspect_content(
        request={"parent": parent, "inspect_config": inspect_config, "item": item}
    )

    # Print out the results.
    if response.result.findings:
        for finding in response.result.findings:
            try:
                if finding.quote:
                    print(f"Quote: {finding.quote}")
            except AttributeError:
                pass
            print(f"Info type: {finding.info_type.name}")
            print(f"Likelihood: {finding.likelihood}")
    else:
        print("No findings.")
```

### Inspect a string (REST)

```text
POST https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/content:inspect?key={YOUR_API_KEY}
```

Adapted (not in the official docs): `infoTypes` is an array in the dlp v2 Discovery document, so the single `{"name":"PHONE_NUMBER"}` object is wrapped in `[ ]`; nothing else changed.

```json
{
  "item":{
    "value":"My phone number is (415) 555-0890"
  },
  "inspectConfig":{
    "includeQuote":true,
    "minLikelihood":"POSSIBLE",
    "infoTypes":[
      {
        "name":"PHONE_NUMBER"
      }
    ]
  }
}
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Best practice, identify and prioritize scanning: choose data initially that poses the highest risk, for example data that is frequently accessed, widely accessible, or unknown.
- Best practice, reduce latency: latency is affected by the amount of data to scan, the storage repository being scanned, and the type and number of infoTypes that are enabled. Enable sampling; avoid enabling infoTypes you don't need (`PERSON_NAME`, `FEMALE_NAME`, `MALE_NAME`, `FIRST_NAME`, `LAST_NAME`, `DATE_OF_BIRTH`, `LOCATION`, `STREET_ADDRESS`, `ORGANIZATION_NAME` can make requests run much more slowly); always specify infoTypes explicitly and do not use an empty infoTypes list; consider organizing the data into a table with rows and columns to reduce network roundtrips.
- Best practice, limit the scope of your first scans: start with a few requests, fine-tune what detectors to enable and what exclusion rules might be needed to reduce false positives, and avoid turning on all infoTypes. `DATE`, `TIME`, `DOMAIN_NAME` and `URL` detect a broad range of findings and may not be useful to turn on.
- Best practice, on-premises, hybrid, and multi-cloud scans: for data outside of Google Cloud, use `content.inspect` and `content.deidentify` to classify findings and pseudonymize content without persisting the content outside of your local storage.
- Corrected from the official docs: the REST input writes `"infoTypes":{` followed by a single `"name":"PHONE_NUMBER"` object; the dlp v2 Discovery document defines `InspectConfig.infoTypes` as an array (`"type": "array"`), so the object is wrapped in `[ ]`.
- Source inconsistency: the Python string sample annotates `max_findings: str = None`, while the file-inspection Python sample on the same page uses `max_findings: Optional[int] = None` and the Discovery document defines `maxFindingsPerRequest` as an int32. The code above is kept as the source writes it.
- The REST sample authenticates with `?key={YOUR_API_KEY}` as the source writes it; restrict any API key you use to the DLP API.
- The source also shows C#, Go, Java, Node.js, PHP and Ruby string-inspection samples, the JSON output, and a full "Inspecting a text file" section (C#, Go, Java, Node.js, Python, Ruby) that sends the file as a `byteItem`; they are not repeated here.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-text (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [inspect-sensitive-text-api.md](./inspect-sensitive-text-api.md)
- [inspecting-structured-text.md](./inspecting-structured-text.md)
- [supported-file-types.md](./supported-file-types.md)
