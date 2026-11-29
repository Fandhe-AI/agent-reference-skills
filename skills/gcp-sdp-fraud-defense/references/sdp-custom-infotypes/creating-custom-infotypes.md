---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes
---

# Custom infoType detectors overview

Sensitive Data Protection (formerly Cloud Data Loss Prevention / Cloud DLP) has many built-in infoType detectors, and you can define your own custom infoType detectors so that inspection or de-identification matches patterns you specify. Custom detectors are defined in a `CustomInfoType` object, which you specify in the `InspectConfig` object.

## Signature / Usage

### Where a CustomInfoType is specified

- Inspection using `projects.content.inspect`.
- Inspection jobs inside `InspectJobConfig`.
- Inspection templates inside `InspectTemplate`.
- De-identification using `projects.content.deidentify`.
- De-identification templates inside `DeidentifyTemplate`.
- Re-identification of content de-identified with FPE in FFX mode using `projects.content.reidentify` (specific to surrogate custom infoType detectors).

### A regex custom infoType in an inspect request

Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-regex (the REST JSON input of its medical record number example):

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

- Types of custom infoType detectors: *regular custom dictionary detectors* are simple word and phrase lists (use them when you have at most several hundred thousand words); *large custom dictionary detectors* are generated from large lists of words or phrases stored in either Cloud Storage or BigQuery (up to tens of millions); *regular expression (regex) detectors* match on a regular expression pattern; *metadata label detectors* match on specific metadata (metadata key-value expression detectors match on specific key-value pairs in content metadata; file label detectors match on file labels, which can represent Google Drive labels or Microsoft sensitivity labels); *surrogate infoType detectors* detect output from the `CryptoReplaceFfxFpeConfig` de-identification transformation and are only used with the `content:reidentify` method to reverse de-identification using format-preserving encryption (FPE) in FFX mode.
- `CustomInfoType` field `"infotype"`: the name of the custom infoType detector, contained in an `InfoType` object.
- `"likelihood"`: the default `Likelihood` value to return for this detector. Alternate `Likelihood` values in `"detectionRules"` supersede it if the finding meets the rule's criteria. If you don't include `"likelihood"`, the detector defaults to `VERY_LIKELY`.
- `"detectionRules"`: a set of `DetectionRule` objects to additionally apply to all findings of this detector; this is where you specify hotword rules, as `HotwordRule` objects. Rules are applied in the order in which they are specified. This field does not apply to `SurrogateType` objects.
- `"sensitivityScore"`: the `SensitivityScore` value to return for this detector; if omitted, the source says the detector defaults to `VERY_LIKELY`. Sensitivity scores are used in data profiles to calculate the sensitivity level.
- One of the following fields, depending on the kind of detector: `"dictionary"` (a `Dictionary` object with a list of words or phrases to search for); `"regex"` (a `Regex` object with a single pattern defining the regular expression); `"surrogateType"` (a `SurrogateType` object which, if present, indicates that the detector is a surrogate); `"storedType"` (a reference to an existing `StoredInfoType` object, required when creating a large custom dictionary detector; regular dictionary or regex detectors are simpler to create with the `dictionary` or `regex` field); `"metadataKeyValueExpression"` (a `MetadataKeyValueExpression` object with regular expressions for the key and value to search for in content metadata); `"fileLabelInfoType"` (a `FileLabelInfoType` object that defines a Google Drive file label or Microsoft sensitivity label to search for).
- Source inconsistency: this page says an omitted `sensitivityScore` defaults to `VERY_LIKELY`; the regex page says matches to a regex detector return a default sensitivity level of `HIGH`.
- Related source topics (not in this category): regular custom dictionary, large custom dictionary (stored infoTypes), metadata label detectors, inspection rules, examples of custom infoType detectors, pseudonymization. Official URLs: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-dictionary , https://docs.cloud.google.com/sensitive-data-protection/docs/creating-stored-infotypes , https://docs.cloud.google.com/sensitive-data-protection/docs/create-custom-infotypes-metadata-labels , https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-rules , https://docs.cloud.google.com/sensitive-data-protection/docs/examples-custom-infotypes
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-regex

## Related

- [creating-custom-infotypes-regex.md](./creating-custom-infotypes-regex.md)
- [creating-custom-infotypes-likelihood.md](./creating-custom-infotypes-likelihood.md)
