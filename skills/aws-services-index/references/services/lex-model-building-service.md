---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json
---

# Amazon Lex Model Building Service (`lex-model-building-service`)

## Signature / Usage

- Amazon Lex is an AWS service for building conversational voice and text interfaces.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json#L164-L171 (the `aws.api#service` trait of `AWSDeepSenseModelBuildingService`, lines 164-171 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Lex Model Building Service",
          "arnNamespace": "lex",
          "cloudFormationName": "LexModelBuildingService",
          "cloudTrailEventSource": "lexmodelbuildingservice.amazonaws.com",
          "docId": "lex-models-2017-04-19",
          "endpointPrefix": "models.lex"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `lex-model-building-service` |
| sdkId | `Lex Model Building Service` |
| API version | `2017-04-19` |
| CLI namespace | `aws lex-models` |
| IAM prefix | `lex` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lex-models/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
