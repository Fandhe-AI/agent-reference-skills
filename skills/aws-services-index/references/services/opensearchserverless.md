---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json
---

# OpenSearch Service Serverless (`opensearchserverless`)

## Signature / Usage

- Use the Amazon OpenSearch Serverless API to create, configure, and manage OpenSearch Serverless collections and security policies.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json#L5700-L5703 (the `aws.api#service` trait of `OpenSearchServerless`, lines 5700-5703 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "OpenSearchServerless",
          "arnNamespace": "aoss"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `opensearchserverless` |
| sdkId | `OpenSearchServerless` |
| API version | `2021-11-01` |
| CLI namespace | `aws opensearchserverless` |
| IAM prefix | `aoss` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchserverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearchserverless/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
