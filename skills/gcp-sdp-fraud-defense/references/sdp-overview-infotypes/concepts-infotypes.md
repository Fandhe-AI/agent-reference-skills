---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-infotypes
---

# InfoTypes and InfoType Detectors

Sensitive Data Protection (formerly Cloud DLP; API `dlp.googleapis.com`) uses information types (infoTypes) to define what it scans for, such as a name, email address, telephone number, identification number, or credit card number. An infoType detector is the detection mechanism that matches an infoType's criteria. Built-in detectors, three kinds of custom detectors, and inspection rules shape what a scan reports.

## Signature / Usage

### Inspect for `PHONE_NUMBER` (Python)

The `PHONE_NUMBER` detector is specified in `inspectConfig`, which instructs Sensitive Data Protection to scan the given string for a phone number. To authenticate to Sensitive Data Protection, set up Application Default Credentials.

```python
import google.cloud.dlp


def inspect_phone_number(
    project: str,
    content_string: str,
) -> None:
    """Uses the Data Loss Prevention API to analyze strings for protected data.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        content_string: The string to inspect phone number from.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Prepare info_types by converting the list of strings into a list of
    # dictionaries (protos are also accepted).
    info_types = [{"name": "PHONE_NUMBER"}]

    # Construct the configuration dictionary.
    inspect_config = {
        "info_types": info_types,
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

### Inspect for `PHONE_NUMBER` (REST)

```text
POST https://dlp.googleapis.com/v2/projects/[PROJECT-ID]/content:inspect?key={YOUR_API_KEY}
```

Adapted (not in the official docs): `inspectConfig.infoTypes` is an array of `InfoType` objects in the DLP v2 Discovery document, so the single object is wrapped in an array.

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

### Custom regex example

A medical record number in the form `###-#-#####` can be matched with this pattern, which matches items like `123-4-56789`.

```text
[1-9]{3}-[1-9]{1}-[1-9]{5}
```

## Notes

- Kinds of infoType detectors: built-in detectors (country- or region-specific and globally applicable data types, plus general infoTypes) are specified by name; the complete list is in the InfoType detector reference or the `infoTypes.list` method. Custom detectors come in three kinds: small custom dictionary detectors (also called regular custom dictionary detectors; simple word lists, up to several tens of thousands of words or phrases, preferred if the list won't change significantly); large custom dictionary detectors (also called stored custom dictionary detectors; generated from lists stored as a text file in Cloud Storage or a column in a BigQuery table, up to tens of millions of words or phrases, for long lists or lists that change frequently; the generated dictionary files are stored in Cloud Storage, include a copy of the source phrase data plus bloom filters, and can't be edited directly); and regular expression (regex) detectors, which can assign a likelihood to each match (do not label every match of a common sequence `VERY_LIKELY`).
- The source's pattern uses `[1-9]`, which does not include `0`: it matches `123-4-56789` but not a number with a zero such as `120-4-56789`. A character class of all digits is `[0-9]`.
- Inspection rules refine the results of built-in or custom detectors. Exclusion rules decrease the quantity or precision of findings (for example, a custom regex that excludes findings ending in "@example.com."). Hotword rules increase the quantity or accuracy of findings (for example, `PERSON_NAME` findings with the word "patient" within a certain character proximity assigned a likelihood of "very likely"). Adjustment rules increase (boost) or decrease likelihood values based on context (for example, `GENERIC_ID` findings in documents that match `DOCUMENT_TYPE/CONTEXT/FINANCE`).
- Choosing between similar infoTypes: use `PASSPORT` if you don't need a specific country (country-specific detectors such as `UK_PASSPORT` may require specific formats or contextual clues); use `PERSON_NAME` for most use cases instead of `FIRST_NAME` or `LAST_NAME` (their findings are always subsets of `PERSON_NAME`); use `DATE_OF_BIRTH` if you don't need all dates (`DATE` finds all dates, including relative dates like today or yesterday, and `TIME` all timestamps); use `STREET_ADDRESS` instead of `LOCATION` (which finds any location regardless of context, for example Paris or Canada); use `GENERIC_ID` or a custom detector when no contextual clues occur near the items; use `GENERIC_ID`, `FINANCIAL_ACCOUNT_NUMBER`, and `MEDICAL_RECORD_NUMBER` for types lacking a common industry definition (medical record numbers, account numbers, PINs, security codes).
- Selection guidelines: for services that don't need financial data, consider `CREDIT_CARD_NUMBER`, `FINANCIAL_ACCOUNT_NUMBER`, and other infoTypes in the industry category `FINANCE`; for data you collect but don't want to share broadly, consider `PHONE_NUMBER`, `EMAIL_ADDRESS`, and other infoTypes in the type category `PII`; for regulated categories, consider type categories `SPII`, `GOVERNMENT_ID`, and `DEMOGRAPHIC` and industry category `HEALTH`.
- Higher-latency detectors (avoid enabling them if you don't need them): `PERSON_NAME`, `FEMALE_NAME`, `MALE_NAME`, `FIRST_NAME`, `LAST_NAME`, `DATE_OF_BIRTH`, `LOCATION`, `STREET_ADDRESS`, `ORGANIZATION_NAME`.
- Likelihood examples for built-in detectors: `"SSN 222-22-2222"` reports `VERY_LIKELY` for `US_SOCIAL_SECURITY_NUMBER` (standard format and nearby context "SSN"); `"999-99-9999"` reports `VERY_UNLIKELY` for `US_SOCIAL_SECURITY_NUMBER` (standard format, but starts with a 9, which is not allowed in Social Security numbers, and lacks context); `"999-98-9999"` reports `POSSIBLE` for `US_INDIVIDUAL_TAXPAYER_IDENTIFICATION_NUMBER` and `VERY_UNLIKELY` for `US_SOCIAL_SECURITY_NUMBER` (standard format for both; starting with a 9 plus another digit check boosts the ITIN; no context lowers both).
- Limit: there is a limit of 150 infoType detectors per request; general infoType detectors make it less likely to reach it.
- You must specify particular infoTypes from the reference in your inspection configuration. If you do not specify any, Sensitive Data Protection uses a default infoTypes list that is intended for testing purposes only and might not suit your use cases. Always specify infoType detectors explicitly; do not use an empty infoTypes list. Avoid enabling higher-latency detectors you do not need: they can make requests run much more slowly.
- Built-in infoType detectors are not a perfectly accurate detection method. For example, they can't guarantee compliance with regulatory requirements. You must decide what data is sensitive and how to best protect it. Google recommends that you test your settings to make sure that your configuration meets your requirements.
- If you set the minimum likelihood of `GENERIC_ID` to a value lower than `POSSIBLE`, you might flag most numeric and alphanumeric entities in your data.
- Detection techniques for built-in detectors: pattern matching, checksum validation, machine learning, and context analysis (for example `CREDIT_CARD_NUMBER` checks known issuer prefixes, validates checksums, analyzes character lengths, and considers context). Country-specific infoTypes support English and the respective country's languages; most global infoTypes work with multiple languages. A finding can be reported for several types at lower likelihood, and fake or sample data may not be reported because it does not pass enough checks. The Sensitive Data Protection Demo (https://cloud.google.com/dlp/demo) can test built-in detectors.
- General infoTypes: a general detector is a superset of specific detectors (for example `DRIVERS_LICENSE_NUMBER` covers `GERMANY_DRIVERS_LICENSE_NUMBER` and `CANADA_DRIVERS_LICENSE_NUMBER`); scanning for both a general and a specific infoType yields two findings for the same string, scanning only the general one yields one. Advantages: often higher recall, simpler requests (`GOVERNMENT_ID` alone includes more than 100 detectors), less likely to hit the 150-detector limit, and new infoTypes added to a general infoType are included automatically. The relationship is many-to-many.
- Custom infoType example: create `INTERNAL_EMAIL_ADDRESS` configured to exclude internal test addresses, scan for `EMAIL_ADDRESS`, and add an exclusion rule that drops findings matching `INTERNAL_EMAIL_ADDRESS`.
- The REST sample puts an API key in the URL query (`?key={YOUR_API_KEY}`), as the source writes it; restrict the key. The source also shows C#, Go, Java, Node.js and PHP versions of the same request, and the JSON output of the REST request (one `PHONE_NUMBER` finding, likelihood `VERY_LIKELY`), which is left out here for size.
- Corrected from the official docs: the REST request body in the source writes `"infoTypes":{` followed by `"name":"PHONE_NUMBER"` and `}` (a single object); `infoTypes` is `"type": "array"` in the DLP v2 Discovery document, so the object is wrapped in `[` and `]`. The source shows the POST line and the body in one indented block; here the POST line is in a `text` fence and the body in a `json` fence.
- Source inconsistency: in the "Large custom dictionary detectors" section, the link text "Creating a stored custom dictionary detector" points to `https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-dictionary` (the small dictionary page), while the section's first link points to `https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes`.
- Distance lines: Cloud Storage and BigQuery, where large custom dictionary word lists live, are covered by `gcp-storage` and `gcp-bigquery`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-infotypes (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [infotypes-reference.md](./infotypes-reference.md)
- [likelihood.md](./likelihood.md)
- [concepts-method-types.md](./concepts-method-types.md)
- [creating-custom-infotypes.md](../sdp-custom-infotypes/creating-custom-infotypes.md)
- Modifying infoType detectors to refine scan results: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-rules
- Listing built-in infoType detectors: https://docs.cloud.google.com/sensitive-data-protection/docs/listing-infotypes
