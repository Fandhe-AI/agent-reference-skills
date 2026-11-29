---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/likelihood
---

# Match Likelihood

Sensitive Data Protection (formerly Cloud DLP; API `dlp.googleapis.com`) categorizes scan results by how likely they are to represent a match, using a bucketized representation of likelihood. Each finding gets a likelihood level; a minimum likelihood level set in the request filters out findings with a lower likelihood.

## Signature / Usage

### Set a minimum likelihood in a `content.inspect` request (REST)

`minLikelihood` is a field of `inspectConfig`. The request below, borrowed from another page of the same documentation (see the Snippet line in Notes), sets it to `POSSIBLE`.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:inspect
```

```json
{
  "item": {
    "value": "My phone number is (800) 555-0123."
  },
  "inspectConfig": {
    "infoTypes": [
      {
        "name": "PHONE_NUMBER"
      },
      {
        "name": "US_TOLLFREE_PHONE_NUMBER"
      }
    ],
    "minLikelihood": "POSSIBLE",
    "limits": {
      "maxFindingsPerItem": 0
    },
    "includeQuote": true
  }
}
```

## Options / Props

### Likelihood levels

| ENUM | Description |
|---|---|
| `VERY_UNLIKELY` | Characterized by the following: - A weak signal. - Absence of contextual clues. - Negative signals for a given infoType. |
| `UNLIKELY` | Characterized by the following: - One or more weak signals. - A stronger signal for another infoType. |
| `POSSIBLE` | Characterized by the following: - One or more signals toward a given infoType. Signals can include passing checksums. - Lack of a strong contextual clue and unique, specific formatting. |
| `LIKELY` | Characterized by one or more strong signals for a given infoType. Signals can include passing checksums, strong contextual clues, and unique, specific formatting. |
| `VERY_LIKELY` | Characterized by having many strong signals for a given infoType. Signals can include passing checksums, strong contextual clues, and unique, specific formatting. |

### Minimum likelihood levels

| Minimum likelihood level | Description |
|---|---|
| `LIKELIHOOD_UNSPECIFIED` | Default value; same as `POSSIBLE`. |
| `VERY_UNLIKELY` | Useful if you need the highest recall. This minimum likelihood level generates the most noise. |
| `UNLIKELY` | Useful if you need higher recall. This minimum likelihood level generates some noise. |
| `POSSIBLE` | Useful if you want a balance of precision and recall. |
| `LIKELY` | Useful if you need a higher precision at the expense of some recall. |
| `VERY_LIKELY` | Useful if you want the highest precision at the expense of recall. |

## Notes

- Sensitive Data Protection filters out any findings that have a lower likelihood than the minimum likelihood level set in the request. With a minimum of `POSSIBLE` you get only findings evaluated as `POSSIBLE`, `LIKELY`, and `VERY_LIKELY`; with `VERY_LIKELY` you get the smallest number of findings. If you don't set a minimum likelihood, or set it to `LIKELIHOOD_UNSPECIFIED`, only findings with a likelihood of `POSSIBLE` and higher are returned.
- A higher minimum usually gives fewer false positives (noise) but can exclude more true positives. Recall is the number of true positive instances out of the total number of relevant instances; precision is the number of true positive instances out of the total number of instances that Sensitive Data Protection identifies. Example: 10 street addresses in a document, 5 identified, only 4 of those actually street addresses: recall 4/10, precision 4/5.
- You can set the same minimum likelihood level for all infoTypes, or specific minimum likelihood levels for specific infoTypes through the `min_likelihood_per_info_type` field of `InspectConfig` (`minLikelihoodPerInfoType` in the DLP v2 Discovery document): https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectConfig#FIELDS.min_likelihood_per_info_type.
- The likelihood level cells keep the source's bullet wording on one line; the source's `<!-- -->` separators are left out.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-api
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/likelihood (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-infotypes.md](./concepts-infotypes.md)
- [infotypes-reference.md](./infotypes-reference.md)
- `InspectConfig` reference: https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectConfig
