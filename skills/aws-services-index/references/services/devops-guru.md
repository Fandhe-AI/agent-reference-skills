---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json
---

# Amazon DevOps Guru (`devops-guru`)

## Signature / Usage

- Amazon DevOps Guru is a fully managed service that helps you identify anomalous behavior in business critical operational applications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json#L558-L564 (the `aws.api#service` trait of `CapstoneControlPlaneService`, lines 558-564 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "DevOps Guru",
          "arnNamespace": "devops-guru",
          "cloudFormationName": "DevOpsGuru",
          "cloudTrailEventSource": "devopsguru.amazonaws.com",
          "endpointPrefix": "devops-guru"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `devops-guru` |
| sdkId | `DevOps Guru` |
| API version | `2020-12-01` |
| CLI namespace | `aws devops-guru` |
| IAM prefix | `devops-guru` |
| Skill | Not yet covered (planned: `aws-observability`) |
| Guides | API Reference: https://docs.aws.amazon.com/devops-guru/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/devops-guru/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devops-guru.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/devops-guru/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
