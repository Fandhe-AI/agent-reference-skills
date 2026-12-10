---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json
---

# Amazon Redshift (`redshift`)

## Signature / Usage

- This is an interface reference for Amazon Redshift.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json#L15857-L15863 (the `aws.api#service` trait of `RedshiftServiceVersion20121201`, lines 15857-15863 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Redshift",
          "arnNamespace": "redshift",
          "cloudFormationName": "Redshift",
          "cloudTrailEventSource": "redshift.amazonaws.com",
          "endpointPrefix": "redshift"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `redshift` |
| sdkId | `Redshift` |
| API version | `2012-12-01` |
| CLI namespace | `aws redshift` |
| IAM prefix | `redshift` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | API Reference: https://docs.aws.amazon.com/redshift/latest/APIReference/<br>Getting Started Guide: https://docs.aws.amazon.com/redshift/latest/gsg/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
