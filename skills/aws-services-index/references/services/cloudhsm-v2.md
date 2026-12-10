---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json
---

# AWS CloudHSM V2 (`cloudhsm-v2`)

## Signature / Usage

- For more information about CloudHSM, see [CloudHSM](http://aws.amazon.com/cloudhsm/) and the [CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json#L293-L300 (the `aws.api#service` trait of `BaldrApiService`, lines 293-300 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudHSM V2",
          "arnNamespace": "cloudhsm",
          "cloudFormationName": "CloudHSMV2",
          "cloudTrailEventSource": "cloudhsmv2.amazonaws.com",
          "docId": "cloudhsmv2-2017-04-28",
          "endpointPrefix": "cloudhsmv2"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudhsm-v2` |
| sdkId | `CloudHSM V2` |
| API version | `2017-04-28` |
| CLI namespace | `aws cloudhsmv2` |
| IAM prefix | `cloudhsm` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudhsmv2/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
