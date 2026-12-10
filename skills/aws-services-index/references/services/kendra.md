---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json
---

# AWSKendraFrontendService (`kendra`)

## Signature / Usage

- Amazon Kendra is a service for indexing large document sets.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json#L236-L242 (the `aws.api#service` trait of `AWSKendraFrontendService`, lines 236-242 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "kendra",
          "arnNamespace": "kendra",
          "cloudFormationName": "Kendra",
          "cloudTrailEventSource": "kendra.amazonaws.com",
          "endpointPrefix": "kendra"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `kendra` |
| sdkId | `kendra` |
| API version | `2019-02-03` |
| CLI namespace | `aws kendra` |
| IAM prefix | `kendra` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kendra/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
