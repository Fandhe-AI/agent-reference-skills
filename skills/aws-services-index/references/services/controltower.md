---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json
---

# AWS Control Tower (`controltower`)

## Signature / Usage

- Amazon Web Services Control Tower offers application programming interface (API) operations that support programmatic interaction with these types of resources:

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json#L39-L45 (the `aws.api#service` trait of `AWSControlTowerApis`, lines 39-45 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ControlTower",
          "cloudFormationName": "ControlTower",
          "arnNamespace": "controltower",
          "endpointPrefix": "controltower",
          "cloudTrailEventSource": "controltower.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `controltower` |
| sdkId | `ControlTower` |
| API version | `2018-05-10` |
| CLI namespace | `aws controltower` |
| IAM prefix | `controltower` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | API Reference: https://docs.aws.amazon.com/controltower/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/controltower/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_controltower.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
