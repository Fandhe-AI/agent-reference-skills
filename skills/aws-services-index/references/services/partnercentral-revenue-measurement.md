---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/partnercentral-revenue-measurement/service/2022-07-26/partnercentral-revenue-measurement-2022-07-26.json
---

# Partner Central Revenue Measurement API (`partnercentral-revenue-measurement`)

## Signature / Usage

- AWS Partner Central Revenue Measurement API for creating, managing, and tracking revenue attributions and their allocations with deal entities such as offers and opportunities.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/partnercentral-revenue-measurement/service/2022-07-26/partnercentral-revenue-measurement-2022-07-26.json#L3433-L3438 (the `aws.api#service` trait of `PartnerCentralRevenueMeasurement`, lines 3433-3438 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "PartnerCentral Revenue Measurement",
          "endpointPrefix": "partnercentral-prm",
          "arnNamespace": "partnercentral",
          "cloudTrailEventSource": "partnercentral-prm.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `partnercentral-revenue-measurement` |
| sdkId | `PartnerCentral Revenue Measurement` |
| API version | `2022-07-26` |
| CLI namespace | `aws partnercentral-revenue-measurement` |
| IAM prefix | `partnercentral` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/partnercentral-revenue-measurement/service/2022-07-26/partnercentral-revenue-measurement-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_partner-central.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/partnercentral-revenue-measurement/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
