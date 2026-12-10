---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/deadline/service/2023-10-12/deadline-2023-10-12.json
---

# AWSDeadlineCloud (`deadline`)

## Signature / Usage

- The Amazon Web Services Deadline Cloud API provides infrastructure and centralized management for your projects.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/deadline/service/2023-10-12/deadline-2023-10-12.json#L7162-L7165 (the `aws.api#service` trait of `Deadline`, lines 7162-7165 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "deadline",
          "arnNamespace": "deadline"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `deadline` |
| sdkId | `deadline` |
| API version | `2023-10-12` |
| CLI namespace | `aws deadline` |
| IAM prefix | `deadline` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/deadline/service/2023-10-12/deadline-2023-10-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_deadline.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/deadline/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
