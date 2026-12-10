---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json
---

# AWS Certificate Manager Private Certificate Authority (`acm-pca`)

## Signature / Usage

- This is the Amazon Web Services Private Certificate Authority API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json#L79-L86 (the `aws.api#service` trait of `ACMPrivateCA`, lines 79-86 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ACM PCA",
          "arnNamespace": "acm-pca",
          "cloudFormationName": "ACMPCA",
          "cloudTrailEventSource": "acm-pca.amazonaws.com",
          "docId": "acm-pca-2017-08-22",
          "endpointPrefix": "acm-pca"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `acm-pca` |
| sdkId | `ACM PCA` |
| API version | `2017-08-22` |
| CLI namespace | `aws acm-pca` |
| IAM prefix | `acm-pca` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
