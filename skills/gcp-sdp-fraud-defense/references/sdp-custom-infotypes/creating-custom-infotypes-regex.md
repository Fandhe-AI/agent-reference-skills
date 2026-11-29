---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-regex
---

# Custom regex detectors

A regular expression (regex) custom infoType detector makes Sensitive Data Protection (formerly Cloud DLP) match content against a regex pattern. For medical record numbers in the form `###-#-#####`, the pattern `[0-9]{3}-[0-9]{1}-[0-9]{5}` matches items like `012-4-56789`.

## Signature / Usage

### Python

```python
import google.cloud.dlp


def inspect_data_with_custom_regex_detector(
    project: str,
    content_string: str,
) -> None:
    """Uses the Data Loss Prevention API to analyze string with medical record
       number custom regex detector

    Args:
        project: The Google Cloud project id to use as a parent resource.
        content_string: The string to inspect.

    Returns:
        None; the response from the API is printed to the terminal.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Construct a custom regex detector info type called "C_MRN",
    # with ###-#-##### pattern, where each # represents a digit from 1 to 9.
    # The detector has a detection likelihood of POSSIBLE.
    custom_info_types = [
        {
            "info_type": {"name": "C_MRN"},
            "regex": {"pattern": "[1-9]{3}-[1-9]{1}-[1-9]{5}"},
            "likelihood": google.cloud.dlp_v2.Likelihood.POSSIBLE,
        }
    ]

    # Construct the configuration dictionary with the custom regex info type.
    inspect_config = {
        "custom_info_types": custom_info_types,
        "include_quote": True,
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
            print(f"Quote: {finding.quote}")
            print(f"Info type: {finding.info_type.name}")
            print(f"Likelihood: {finding.likelihood}")
    else:
        print("No findings.")
```

### REST

The source's HTTP method and URL:

```text
POST https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/content:inspect?key={YOUR_API_KEY}
```

JSON input:

```json
{
  "item":{
    "value":"Patients MRN 444-5-22222"
  },
  "inspectConfig":{
    "customInfoTypes":[
      {
        "infoType":{
          "name":"C_MRN"
        },
        "regex":{
          "pattern":"[1-9]{3}-[1-9]{1}-[1-9]{5}"
        },
        "likelihood":"POSSIBLE"
      }
    ]
  }
}
```

## Notes

- Anatomy of a regex detector (`CustomInfoType`): the name you want to give the detector, within an `InfoType` object; an optional `Likelihood` value (if you omit it, regex matches return a default likelihood of `VERY_LIKELY`; if the detector returns too many false positives, try reducing the base likelihood and using detection rules to boost the likelihood using contextual information); optional `DetectionRule`s, or hotword rules, which adjust the likelihood of findings within a given proximity of specified hotwords; an optional `SensitivityScore` value (if you omit it, matches return a default sensitivity level of `HIGH`; sensitivity scores are used in data profiles); a `Regex` object consisting of a single pattern defining the regular expression.
- The example matches a medical record number in the input text and assigns each match a likelihood of `POSSIBLE`.
- The REST sample authenticates with `?key={YOUR_API_KEY}` as the source writes it; restrict any API key you use to the DLP API.
- You can also create a custom regex detector by referencing an existing `StoredInfoType` in the `storedType` field, but this requires you to first create a `StoredInfoType` of type `Regex`; in most cases it's simpler to define the `Regex` object directly in the `regex` field.
- Source inconsistency: the prose pattern is `[0-9]{3}-[0-9]{1}-[0-9]{5}` while the code samples use `[1-9]{3}-[1-9]{1}-[1-9]{5}` (the sample comment says each `#` is a digit from 1 to 9).
- The source's JSON anatomy template (not valid JSON) and the JSON output are not reproduced here. The source also shows C#, Go, Java, Node.js and PHP samples.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-regex (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [creating-custom-infotypes.md](./creating-custom-infotypes.md)
- [creating-custom-infotypes-likelihood.md](./creating-custom-infotypes-likelihood.md)
