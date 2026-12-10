---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json
---

# Amazon Lex Runtime V2 (`lex-runtime-v2`)

## Signature / Usage

- This section contains documentation for the Amazon Lex V2 Runtime V2 API operations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json#L56-L63 (the `aws.api#service` trait of `AWSDeepSenseRunTimeServiceApi2_0`, lines 56-63 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Lex Runtime V2",
          "arnNamespace": "lex",
          "cloudFormationName": "LexRuntimeV2",
          "cloudTrailEventSource": "lexruntimev2.amazonaws.com",
          "docId": "runtime.lex.v2-2020-08-07",
          "endpointPrefix": "runtime-v2-lex"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `lex-runtime-v2` |
| sdkId | `Lex Runtime V2` |
| API version | `2020-08-07` |
| CLI namespace | `aws lexv2-runtime` |
| IAM prefix | `lex` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-runtime/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
