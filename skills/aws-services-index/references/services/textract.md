---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json
---

# Amazon Textract (`textract`)

## Signature / Usage

- Amazon Textract detects and analyzes text in documents and converts it into machine-readable text.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json#L6878-L6884 (the `aws.api#service` trait of `Textract`, lines 6878-6884 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Textract",
          "arnNamespace": "textract",
          "cloudFormationName": "Textract",
          "cloudTrailEventSource": "textract.amazonaws.com",
          "endpointPrefix": "textract"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `textract` |
| sdkId | `Textract` |
| API version | `2018-06-27` |
| CLI namespace | `aws textract` |
| IAM prefix | `textract` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | API Reference: https://docs.aws.amazon.com/textract/latest/APIReference/<br>Developer Guide: https://docs.aws.amazon.com/textract/latest/dg/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/textract/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
