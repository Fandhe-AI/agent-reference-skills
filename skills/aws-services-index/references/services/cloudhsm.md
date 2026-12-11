---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json
---

# Amazon CloudHSM (`cloudhsm`)

## Signature / Usage

- This is documentation for AWS CloudHSM Classic.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json#L236-L242 (the `aws.api#service` trait of `CloudHsmFrontendService`, lines 236-242 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudHSM",
          "arnNamespace": "cloudhsm",
          "cloudFormationName": "CloudHSM",
          "cloudTrailEventSource": "cloudhsm.amazonaws.com",
          "endpointPrefix": "cloudhsm"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudhsm` |
| sdkId | `CloudHSM` |
| API version | `2014-05-30` |
| CLI namespace | `aws cloudhsm` |
| IAM prefix | `cloudhsm` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudhsm/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
