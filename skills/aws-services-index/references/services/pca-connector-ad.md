---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json
---

# PcaConnectorAd (`pca-connector-ad`)

## Signature / Usage

- Amazon Web Services Private CA Connector for Active Directory creates a connector between Amazon Web Services Private CA and Active Directory (AD) that enables you to provision security certificates for AD signed by a private CA that you own.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json#L3332-L3338 (the `aws.api#service` trait of `PcaConnectorAd`, lines 3332-3338 of the model file, verbatim):

```json
        "aws.api#service": {
          "arnNamespace": "pca-connector-ad",
          "cloudFormationName": "PCAConnectorAD",
          "sdkId": "Pca Connector Ad",
          "serviceName": "pca-connector-ad",
          "cloudTrailEventSource": "pca-connector-ad.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `pca-connector-ad` |
| sdkId | `Pca Connector Ad` |
| API version | `2018-05-10` |
| CLI namespace | `aws pca-connector-ad` |
| IAM prefix | `pca-connector-ad` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pca-connector-ad.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pca-connector-ad/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
