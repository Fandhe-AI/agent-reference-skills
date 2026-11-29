---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-likelihood
---

# Setting the match likelihood of a table column with a hotword rule

A hotword rule can set the match likelihood of an entire column of data, for example to exclude a column from inspection results. The example table has one column with placeholder Social Security numbers (SSNs) and another with real SSNs; the hotword rule assigns a low likelihood to findings in the `Fake Social Security Number` column, and `minLikelihood` excludes them from the results.

## Signature / Usage

### Request (REST)

The example requires an OAuth 2.0 access token.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:inspect
```

```json
{
  "item": {
    "table": {
      "headers": [
        {
          "name": "Fake Social Security Number"
        },
        {
          "name": "Real Social Security Number"
        }
      ],
      "rows": [
        {
          "values": [
            {
              "stringValue": "111-11-1111"
            },
            {
              "stringValue": "222-22-2222"
            }
          ]
        }
      ]
    }
  },
  "inspectConfig": {
    "infoTypes": [
      {
        "name": "US_SOCIAL_SECURITY_NUMBER"
      }
    ],
    "includeQuote": true,
    "ruleSet": [
      {
        "infoTypes": [
          {
            "name": "US_SOCIAL_SECURITY_NUMBER"
          }
        ],
        "rules": [
          {
            "hotwordRule": {
              "hotwordRegex": {
                "pattern": "(Fake Social Security Number)"
              },
              "likelihoodAdjustment": {
                "fixedLikelihood": "VERY_UNLIKELY"
              },
              "proximity": {
                "windowBefore": 1
              }
            }
          }
        ]
      }
    ],
    "minLikelihood": "POSSIBLE"
  }
}
```

### Response

```json
{
  "result": {
    "findings": [
      {
        "quote": "222-22-2222",
        "infoType": {
          "name": "US_SOCIAL_SECURITY_NUMBER"
        },
        "likelihood": "VERY_LIKELY",
        "location": {
          "byteRange": {
            "end": "11"
          },
          "codepointRange": {
            "end": "11"
          },
          "contentLocations": [
            {
              "recordLocation": {
                "fieldId": {
                  "name": "Real Social Security Number"
                },
                "tableLocation": {}
              }
            }
          ]
        },
        "createTime": "TIMESTAMP",
        "findingId": "TIMESTAMP"
      }
    ]
  }
}
```

## Options / Props

### Example table

| Fake Social Security Number | Real Social Security Number |
|---|---|
| 111-11-1111 | 222-22-2222 |

## Notes

- The hotword rule is applied to the `US_SOCIAL_SECURITY_NUMBER` infoType. The hotword regular expression `(Fake Social Security Number)` contains the name of the column that has the placeholder values.
- The `windowBefore` property is set to 1, which means that the hotword is in a column header, and the findings must be in the column. For each `US_SOCIAL_SECURITY_NUMBER` finding in this column, the likelihood level is set to `VERY_UNLIKELY`.
- The `minLikelihood` property is set to `POSSIBLE`, so any finding with a likelihood level lower than `POSSIBLE` is excluded from the inspection results: `111-11-1111` is excluded and only `222-22-2222` in the `Real Social Security Number` column is returned. Removing the rule set returns `111-11-1111` as well.
- The source recommends an `ExcludeByHotword` exclusion rule as the approach for excluding an entire column of data from results: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-rules#exclude-by-hotword-structured
- Example data (SSNs) is the source's placeholder data, copied as written. The source also shows C#, Go, Java, Node.js, PHP and Python samples; they are omitted here.
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-likelihood (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [creating-custom-infotypes-likelihood.md](./creating-custom-infotypes-likelihood.md)
- [creating-custom-infotypes.md](./creating-custom-infotypes.md)
