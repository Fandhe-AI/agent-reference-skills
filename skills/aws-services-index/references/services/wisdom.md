---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wisdom/service/2020-10-19/wisdom-2020-10-19.json
---

# Amazon Connect Wisdom Service (`wisdom`)

## Signature / Usage

- Amazon Connect Wisdom delivers agents the information they need to solve customer issues as they're actively speaking with customers.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wisdom/service/2020-10-19/wisdom-2020-10-19.json#L6294-L6298 (the `aws.api#service` trait of `WisdomService`, lines 6294-6298 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Wisdom",
          "arnNamespace": "wisdom",
          "cloudFormationName": "Wisdom"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `wisdom` |
| sdkId | `Wisdom` |
| API version | `2020-10-19` |
| CLI namespace | `aws wisdom` |
| IAM prefix | `wisdom` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wisdom/service/2020-10-19/wisdom-2020-10-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_q-in-connect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/wisdom/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
