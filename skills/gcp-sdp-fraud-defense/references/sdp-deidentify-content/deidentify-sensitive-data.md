---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data
---

# De-identify sensitive data in content

Sensitive Data Protection can de-identify sensitive data in text content, including text stored in container structures such as tables, with the `content.deidentify` method (`projects.content.deidentify`). The API detects sensitive data such as personally identifiable information (PII) and uses a de-identification transformation to mask, delete, or otherwise obscure it. Techniques include masking characters with a symbol such as an asterisk (`*`) or hash (`#`), replacing each instance with a token (surrogate) string, and encrypting and replacing the data with a randomly generated or pre-determined key. Requests can be sent as JSON over HTTPS, with the CLI, or with the client libraries.

## Signature / Usage

### API overview

A de-identification call has three parts:

- The data to inspect: a string or table structure (`ContentItem`).
- What to inspect for: `InspectConfig` (what infoTypes to look for, whether to filter findings above a likelihood threshold, whether to return no more than a certain number of results). Include the infoTypes you want to scan for; otherwise Sensitive Data Protection scans for a default set of infoTypes (`ALL_BASIC`), which can add latency. An `InspectConfig` is required, with one exception (see Record transformations in Notes).
- What to do with the findings: `DeidentifyConfig`.

The API returns the same items you gave it, in the same format, with any text identified as sensitive de-identified.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:deidentify
```

### infoType transformation: replaceConfig (Python)

`replaceConfig` (a `ReplaceValueConfig`) replaces matched input values with a value you specify; with `[email-address]` for `EMAIL_ADDRESS`, `... my email address is aabernathy@example.com.` becomes `... my email address is [email-address].`

```python
from typing import List

import google.cloud.dlp


def deidentify_with_replace(
    project: str,
    input_str: str,
    info_types: List[str],
    replacement_str: str = "REPLACEMENT_STR",
) -> None:
    """Uses the Data Loss Prevention API to deidentify sensitive data in a
    string by replacing matched input values with a value you specify.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        input_str: The string to deidentify (will be treated as text).
        info_types: A list of strings representing info types to look for.
        replacement_str: The string to replace all values that match given
            info types.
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
                {
                    "primitive_transformation": {
                        "replace_config": {
                            "new_value": {"string_value": replacement_str}
                        }
                    }
                }
            ]
        }
    }

    # Construct item
    item = {"value": input_str}

    # Call the API
    response = dlp.deidentify_content(
        request={
            "parent": parent,
            "deidentify_config": deidentify_config,
            "inspect_config": inspect_config,
            "item": item,
        }
    )

    # Print out the results.
    print(response.item.value)
```

### redactConfig (Python excerpt)

`redactConfig` removes the matched value (`... my email address is .`); it has no arguments. Excerpt: only the `deidentify_config` assignment from the body of the source's `deidentify_with_redact` function; the imports, client, `parent`, `inspect_config` and the API call are left out (the same pattern as the `replaceConfig` function above).

```python
    deidentify_config = {
        "info_type_transformations": {
            "transformations": [{"primitive_transformation": {"redact_config": {}}}]
        }
    }
```

### dateShiftConfig (Python excerpt)

`dateShiftConfig` (a `DateShiftConfig`) shifts dates by a random number of days while preserving the sequence and duration of a period of time; shifting is usually done in context to an individual or an entity, with the same shift differential for all dates of one individual. Excerpt from the body of the source's `deidentify_with_date_shift` function: only the `date_shift_config` construction; the imports, client, `parent`, the CSV reading and table construction, the `record_transformations` `deidentify_config` that uses `date_shift_config`, the API call and the CSV output are left out.

```python
    date_shift_config = {
        "lower_bound_days": lower_bound_days,
        "upper_bound_days": upper_bound_days,
    }

    # If using a Cloud KMS key, add it to the date_shift_config.
    # The wrapped key is base64-encoded, but the library expects a binary
    # string, so decode it here.
    if context_field_id and key_name and wrapped_key:
        date_shift_config["context"] = {"name": context_field_id}
        date_shift_config["crypto_key"] = {
            "kms_wrapped": {
                "wrapped_key": base64.b64decode(wrapped_key),
                "crypto_key_name": key_name,
            }
        }
    elif context_field_id or key_name or wrapped_key:
        raise ValueError(
            """You must set either ALL or NONE of
        [context_field_id, key_name, wrapped_key]!"""
        )
```

### cryptoReplaceFfxFpeConfig (Python excerpt)

`cryptoReplaceFfxFpeConfig` performs pseudonymization by replacing an input value with a token: the encrypted input value, of the same length, computed using format-preserving encryption in FFX mode (FPE-FFX) keyed on `cryptoKey`, and made of the characters specified by `alphabet`. Excerpt from the body of the source's `deidentify_with_fpe` function: only the wrapped-key decoding and the `crypto_replace_ffx_fpe_config` construction; the imports, client, `parent`, `inspect_config`, the rest of `deidentify_config` and the API call are left out.

```python
    # The wrapped key is base64-encoded, but the library expects a binary
    # string, so decode it here.
    wrapped_key = base64.b64decode(wrapped_key)

    # Construct FPE configuration dictionary
    crypto_replace_ffx_fpe_config = {
        "crypto_key": {
            "kms_wrapped": {"wrapped_key": wrapped_key, "crypto_key_name": key_name}
        },
        "common_alphabet": alphabet,
    }

    # Add surrogate type
    if surrogate_type:
        crypto_replace_ffx_fpe_config["surrogate_info_type"] = {"name": surrogate_type}
```

### bucketingConfig (custom buckets)

The source's example defines three buckets with `integerValue` `min` / `max` and `replacementValue` strings: `min` 1 / `max` 30 for `LOW`, `min` 31 / `max` 65 for `MEDIUM` and `min` 66 / `max` 100 for `HIGH`. `min` is inclusive and `max` is exclusive, so these bounds leave 30, 65 and 100 outside every bucket; to replace the integer values 1-30 with `LOW`, 31-65 with `MEDIUM` and 66-100 with `HIGH`, set `max` to 31, 66 and 101. If a value falls outside of the defined ranges, the returned `TransformationSummary` contains an error message. The JSON fragment is omitted here.

### Record transformations: field transformations (REST)

The example sends a `projects.content.deidentify` request with two field transformations: the first applies to `column1` and `column2` and, because its transformation type is a `primitiveTransformation` (a `CryptoDeterministicConfig`), transforms the entire field; the second applies to `column3` and, because its type is `infoTypeTransformations`, applies `ReplaceWithInfoTypeConfig` only to content that matches the infoType in the inspection configuration (`EMAIL_ADDRESS`). Replace `PROJECT_ID` with your Google Cloud project ID.

Request JSON body:

```json
{
  "item": {
    "table": {
      "headers": [
        {
          "name": "column1"
        },
        {
          "name": "column2"
        },
        {
          "name": "column3"
        }
      ],
      "rows": [
        {
          "values": [
            {
              "stringValue": "Example string 1"
            },
            {
              "stringValue": "Example string 2"
            },
            {
              "stringValue": "My email address is dani@example.org"
            }
          ]
        },
        {
          "values": [
            {
              "stringValue": "Example string 1"
            },
            {
              "stringValue": "Example string 3"
            },
            {
              "stringValue": "My email address is cruz@example.org"
            }
          ]
        }
      ]
    }
  },
  "deidentifyConfig": {
    "recordTransformations": {
      "fieldTransformations": [
        {
          "fields": [
            {
              "name": "column1"
            },
            {
              "name": "column2"
            }
          ],
          "primitiveTransformation": {
            "cryptoDeterministicConfig": {
              "cryptoKey": {
                "unwrapped": {
                  "key": "YWJjZGVmZ2hpamtsbW5vcA=="
                }
              }
            }
          }
        },
        {
          "fields": [
            {
              "name": "column3"
            }
          ],
          "infoTypeTransformations": {
            "transformations": [
              {
                "primitiveTransformation": {
                  "replaceWithInfoTypeConfig": {}
                }
              }
            ]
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

Save the body as `deidentify-tabular-content-request.json` and send it (the source also shows a PowerShell form):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @deidentify-tabular-content-request.json \
     "https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:deidentify"
```

## Options / Props

### timePartConfig example (`partToExtract` = `YEAR`)

| Original values | Transformed values |
|---|---|
| `9/21/1976` | `1976` |
| `6/7/1945` | `1945` |
| `1/20/2009` | `2009` |
| `7/4/1776` | `1776` |
| `8/1/1984` | `1984` |
| `4/21/1982` | `1982` |

## Notes

- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Detection criteria: *built-in infoType detectors* include detectors for country- or region-specific sensitive data types as well as globally applicable data types. *Regular custom dictionary detectors* are simple word lists (use them for up to several tens of thousands of words or phrases; preferred if you don't anticipate the list changing significantly). *Stored custom dictionary detectors* are generated from large lists of words or phrases stored in either Cloud Storage or BigQuery (up to tens of millions). *Regular expressions (regex) detectors* match on a regular expression pattern.
- Transformation categories: you must specify one or more transformations in `DeidentifyConfig`. `InfoTypeTransformations` are only applied to values within submitted text that are identified as a specific infoType; each `InfoTypeTransformation` specifies one or more infoTypes (`infoTypes[]`) and a `PrimitiveTransformation`. `RecordTransformations` are only applied to values within submitted tabular text data that are identified as a specific infoType, or on an entire column of tabular data.
- Specifying an infoType in an infoType transformation is optional, but not specifying at least one infoType in `InspectConfig` makes the transformation apply to all built-in infoTypes that don't have a transformation provided; the source says this is not recommended because it can cause decreased performance and increased cost.
- You must specify at least one primitive transformation. For all transformation methods, see the Transformation reference (https://docs.cloud.google.com/sensitive-data-protection/docs/transformations-reference).
- `characterMaskConfig` (a `CharacterMaskConfig`) partially masks a string by replacing a given number of characters with a fixed character; masking can start from the beginning or end of the string, and it also works with number types such as long integers. Arguments: `maskingCharacter` (the character used to mask each character of a sensitive value, for example `*` or `#`); `numberToMask` (if you don't set it, all matching characters are masked); `reverseOrder` (true masks from the end toward the beginning; false starts at the beginning); `charactersToIgnore[]` (one or more characters to skip, or a `CharsToIgnore` group of common characters). Masking `EMAIL_ADDRESS` with `#` except `.` and `@` returns `##########@#######.###`.
- `cryptoHashConfig` (a `CryptoHashConfig`) performs pseudonymization by replacing the input value with a keyed hash: an HMAC-SHA-256 of the input value computed with the `CryptoKey`, which must be either 32 or 64 bytes in size. It is one-way (it can't be reversed), and the same value can't be reproduced with a plain SHA-256 that does not use the key; the output is a base64-encoded representation of the hashed output; currently only string and integer values can be hashed.
- Corrected from the official docs: this page's source says "The digest is computed by taking the SHA-256 hash of the input value." The Pseudonymization page says the input value "is hashed using HMAC-SHA-256 with a cryptographic key" (https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization, retrieved 2026-11-28), and the Transformation reference says the hash value "is generated by using a SHA-256-based message authentication code (HMAC-SHA-256) on the input value with a `CryptoKey`" (https://docs.cloud.google.com/sensitive-data-protection/docs/transformations-reference, retrieved 2026-11-28), so the description above uses HMAC-SHA-256.
- `cryptoReplaceFfxFpeConfig`: the source lists `NUMERIC`, `HEXADECIMAL`, `UPPER_CASE_ALPHA_NUMERIC` and `ALPHA_NUMERIC` as the valid `alphabet` options; these are the `commonAlphabet` values, and `GooglePrivacyDlpV2CryptoReplaceFfxFpeConfig` in the DLP v2 Discovery document also accepts `customAlphabet` (2 to 95 characters) or `radix` (2 to 95) instead (see the Pseudonymization page). The input value must be at least two characters long (or the empty string) and made of the characters of an `alphabet`, which can have between 2 and 95 characters (95 = all printable characters in the US-ASCII character set). You provide the key by embedding it unencrypted in the API request (not recommended), by requesting that Sensitive Data Protection generate it, or by embedding it encrypted (wrapped with a Cloud KMS key).
- By design, FPE-FFX preserves the length and character set of the input, so it lacks authentication and an initialization vector, which would cause a length expansion in the output token. The source recommends other methods like AES-SIV (`cryptoDeterministicConfig`) for tokenization unless length and character set preservation are strict requirements, for example backward compatibility with a legacy data system. Re-identification examples for `CryptoReplaceFfxFpeConfig`: https://docs.cloud.google.com/sensitive-data-protection/docs/transformations-reference#fpe-reid-examples
- Wrapped keys: the value returned by key wrapping is a base64-encoded string by default and must be decoded into a byte string before it is set (Python `base64.b64decode`, Java `ByteString.copyFrom(BaseEncoding.base64().decode(wrappedKey))`, PHP `base64_decode`, C# `ByteString.FromBase64`). This decoding is for the client libraries; in a REST JSON request, `kmsWrapped.wrappedKey` has `"format": "byte"` in the DLP v2 Discovery document and takes the base64 string. Cloud KMS keeps only the key encryption key, so store the wrapped key (the `ciphertext` from Cloud KMS) and the Cloud KMS key name yourself and send both (`wrappedKey` and `cryptoKeyName`, both required in `GooglePrivacyDlpV2KmsWrappedCryptoKey`) in each de-identify and re-identify request (in the request itself or in the template it references).
- Cloud KMS charges apply for cryptographic operations. Cloud HSM and Cloud EKM keys consume Cloud KMS quota on the project that contains the key; with a software Cloud KMS key, no quota values apply. Cloud KMS itself is covered by `gcp-security`.
- Date shifting: the Node.js, Python, PHP and C# samples require ALL or NONE of the context field, KMS key name and wrapped key.
- Bucketing: `fixedSizeBucketingConfig` and `bucketingConfig` mask numerical data by bucketing it into ranges; the resulting range is a hyphenated string of a lower bound, a hyphen and an upper bound. `fixedSizeBucketingConfig` uses `lowerBound` (values less than it are grouped in a single bucket), `upperBound` (values greater than it are grouped in a single bucket) and `bucketSize` (the size of each bucket other than the minimum and maximum buckets); with `lowerBound` 10, `upperBound` 89 and `bucketSize` 10 the buckets are -10, 10-20, 20-30, 30-40, 40-50, 50-60, 60-70, 70-80, 80-89, 89+.
- `bucketingConfig` takes a `buckets[]` array of `Bucket` objects, each with `min` (inclusive; omit for no lower bound), `max` (exclusive; omit for no upper bound) and `replacementValue` (if omitted, a hyphenated `min-max` range is used); each maximum and minimum value pair must have the same type.
- Source inconsistency: the source says that if you don't provide a `replacementValue`, a hyphenated `min-max` range is used, while `replacementValue` in `GooglePrivacyDlpV2Bucket` (DLP v2 Discovery document `dlp.v2.json`) is "Required. Replacement value for this bucket."; both are kept as written.
- Corrected from the official docs: for the bucket bounds 1/30, 31/65 and 66/100 the source says "Integer values falling between 1 and 30 are masked by being replaced with `LOW`", and likewise 31-65 with `MEDIUM` and 66-100 with `HIGH`. In the DLP v2 Discovery document (`dlp.v2.json`, `GooglePrivacyDlpV2Bucket`), `min` is "Lower bound of the range, inclusive" and `max` is "Upper bound of the range, exclusive", so 30, 65 and 100 match no bucket; the description above gives the `max` values (31, 66, 101) that produce the stated ranges.
- `replaceWithInfoTypeConfig` replaces each matched value with the name of the infoType (`... my email address is EMAIL_ADDRESS.`); it has no arguments.
- `timePartConfig` (a `TimePartConfig`) preserves a portion of a matched `Date`, `Timestamp` or `TimeOfDay` value; its `partToExtract` argument can be set to any of the `TimePart` enumerated values, including year, month, day of the month, and so on (`TimePart` in the DLP v2 Discovery document: `YEAR`, `MONTH`, `DAY_OF_MONTH`, `DAY_OF_WEEK`, `WEEK_OF_YEAR`, `HOUR_OF_DAY`).
- Record transformations: to use `RecordTransformations` in `content.deidentify`, the `item` must be of type `Table`. Subcategories: `fieldTransformations[]` and `recordSuppressions[]` (records that match any suppression rule are omitted from the output).
- Each `FieldTransformation` has `fields` (one or more `FieldID` input fields), `condition` (a `RecordCondition` that must evaluate to true for the transformation to be applied; for example, redact a field only if the birthdate field puts a person's age at 85 or above) and one of `infoTypeTransformations` (treat the field as free text and transform only content that matches an `InfoType`) or `primitiveTransformation` (transform the entire field); specifying one is required. If `RecordTransformations` contains only a `primitiveTransformation` and no `infoTypeTransformations`, you don't need an `InspectConfig`; if you send one, it is ignored.
- Record suppressions: field transformations and record suppressions can be applied in the same request. Each `RecordSuppression` contains a single `RecordCondition`, which contains a single `Expressions` object with `logicalOperator` (a `LogicalOperator` value) and `conditions` (one or more `Condition` objects). A `Condition` compares a field value and another value, both of type `string`, `boolean`, `integer`, `double`, `Timestamp` or `TimeOfDay`; if the comparison evaluates to true, the record is suppressed. If the compared values are not the same type, a warning is given and the condition evaluates to false. `GooglePrivacyDlpV2Condition` in the DLP v2 Discovery document is more specific: the types of `value` and `field` don't need to match; `EQUAL_TO` and `NOT_EQUAL_TO` attempt to compare even with incompatible types; a `string` value can be compared against all other types; and the warning and `false` result apply when the comparison fails because of a type mismatch.
- Unwrapped key in the table example: the source warns "For demonstration purposes, this example uses an unwrapped key. Don't use this key for actual sensitive workloads. Google recommends that you use a wrapped key instead." Production uses a Cloud KMS-wrapped key (the source points to its "De-identify and re-identify sensitive data" page for creating and using one).
- Reversible transformations: data de-identified with `CryptoReplaceFfxFpeConfig` or `CryptoDeterministicConfig` can be re-identified as long as you have the `CryptoKey` used to de-identify it (for a Cloud KMS wrapped key, the same `wrappedKey` and `cryptoKeyName`). To re-identify unstructured text, the surrogate annotation is also needed, and a context tweak used at de-identification (structured data) must be supplied again (Pseudonymization page).
- Limit on the number of findings: if a request has more than 3,000 findings, Sensitive Data Protection returns `Too many findings to de-identify. Retry with a smaller request.`; the returned findings are an arbitrary subset of all findings, so break the request into smaller batches.
- Omitted code forms: the source also shows Java, C#, Go, PHP and Node.js for the same transformations, the Python `character_mask_config` sample, the REST JSON input / output pairs for replace, redact and character masking, the `bucketingConfig` JSON example (summarized in prose), and the PowerShell form and JSON response of the table example.
- The source's REST samples for replace, redact and masking post to `https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/content:deidentify?key={YOUR_API_KEY}`; if you use an API key instead of OAuth, restrict the key. The curl form above uses an access token.
- Stored custom dictionaries read from Cloud Storage or BigQuery data; those products are covered by `gcp-storage` and `gcp-bigquery`.
- Example data (names, email addresses) is sample data copied from the source.
