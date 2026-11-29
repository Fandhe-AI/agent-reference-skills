---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-likelihood
---

# Customizing match likelihood with hotword rules

Hotword rules extend built-in and custom infoType detectors with context rules: Sensitive Data Protection adjusts the likelihood of a finding depending on whether a hotword occurs near it. A hotword rule is a kind of inspection rule, specified in rule sets, and each rule applies to a set of built-in or custom infoTypes. An infoType detector can have zero or more hotword rules, each defined as a `HotwordRule` object inside the `rules` array of the inspection configuration.

## Signature / Usage

### Hotword rule structure

```text
"rules":[
  {
    "hotwordRule":{
      "hotwordRegex":{
        "pattern":"REGEX_PATTERN"
      },
      "proximity":{
        "windowAfter":"NUM_CHARS_TO_CONSIDER_AFTER_FINDING",
        "windowBefore":"NUM_CHARS_TO_CONSIDER_BEFORE_FINDING"
      }
      "likelihoodAdjustment":{
        "fixedLikelihood":"LIKELIHOOD_VALUE"
             -- OR --
        "relativeLikelihood":"LIKELIHOOD_ADJUSTMENT"
      },
    }
  },
  ...
]
```

### Example: boost medical record number findings that follow a hotword (REST)

The request defines the `C_MRN` custom infoType (regular expression `[0-9]{3}-[0-9]{1}-[0-9]{5}`); the regular expression `(?i)(mrn|medical)(?-i)` defines the hotword, searched for within the range of characters set in `proximity`; for each `C_MRN` finding that has a hotword within that range, the likelihood is set to `VERY_LIKELY`. The example requires an OAuth 2.0 access token.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:inspect
```

Adapted (not in the official docs): removed the trailing comma after `"likelihood":"POSSIBLE"` so the JSON is valid.

```json
{
  "item":{
    "value":"Patient's MRN 444-5-22222 and just a number 333-2-33333"
  },
  "inspectConfig":{
    "customInfoTypes":[
      {
        "infoType":{
          "name":"C_MRN"
        },
        "regex":{
          "pattern":"[0-9]{3}-[0-9]{1}-[0-9]{5}"
        },
        "likelihood":"POSSIBLE"
      }
    ],
    "ruleSet":[
        {
        "infoTypes": [{"name" : "C_MRN"}],
        "rules":[
          {
            "hotwordRule":{
              "hotwordRegex":{
                "pattern":"(?i)(mrn|medical)(?-i)"
              },
              "likelihoodAdjustment":{
                "fixedLikelihood":"VERY_LIKELY"
              },
              "proximity":{
                "windowBefore":10
              }
            }
          }
        ]
      }
    ]
  }
}
```

## Notes

- Replace the placeholders: `REGEX_PATTERN` is a regular expression (`Regex` object) that defines what qualifies as a hotword; `NUM_CHARS_TO_CONSIDER_AFTER_FINDING` and `NUM_CHARS_TO_CONSIDER_BEFORE_FINDING` are ranges of characters after and before the finding that Sensitive Data Protection analyzes to determine whether a hotword occurs near the finding; `LIKELIHOOD_VALUE` is a fixed `Likelihood` level to set the finding to; `LIKELIHOOD_ADJUSTMENT` is a number that indicates how much to increase or decrease the likelihood of the finding.
- `relativeLikelihood`: a positive integer increases the likelihood level, and a negative integer decreases it. For example, if a finding would be `POSSIBLE` without the detection rule and `relativeLikelihood` is 1, the finding is upgraded to `LIKELY`; if `relativeLikelihood` is -1, it is downgraded to `UNLIKELY`. Likelihood can never drop lower than `VERY_UNLIKELY` or exceed `VERY_LIKELY`; in these cases the level remains the same (base `VERY_LIKELY` with `relativeLikelihood` 1 remains `VERY_LIKELY`).
- Example values from the source: `123-4-56789` would match as `POSSIBLE`; `MRN 123-4-56789` would match as `VERY_LIKELY`.
- The hotword structure is shown as `text` because the source template is not valid JSON (it contains `-- OR --`, `...`, a missing comma and trailing commas).
- Corrected from the official docs: the REST input for the MRN example has a trailing comma (`"likelihood":"POSSIBLE",`) before the closing brace of the custom infoType; it was removed.
- In the source's abbreviated JSON output (not reproduced), the first finding, which had an MRN within the set `proximity`, gets `VERY_LIKELY`; the second finding lacked the context, so its `likelihood` stayed at `POSSIBLE`.
- Source inconsistency: the MRN regex is `[0-9]{3}-[0-9]{1}-[0-9]{5}` in prose and REST, and `[1-9]{3}-[1-9]{1}-[1-9]{5}` in the Python / client samples.
- The source also shows C#, Go, Java, Node.js, PHP and Python samples for the MRN example; they are omitted here for size. The table-column example of the same source page is on its own page.
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-likelihood (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [creating-custom-infotypes-likelihood-table-column.md](./creating-custom-infotypes-likelihood-table-column.md)
- [creating-custom-infotypes.md](./creating-custom-infotypes.md)
- [creating-custom-infotypes-regex.md](./creating-custom-infotypes-regex.md)
