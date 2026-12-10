---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json
---

# Amazon CloudSearch Domain (`cloudsearch-domain`)

## Signature / Usage

- You use the AmazonCloudSearch2013 API to upload documents to a search domain and search those documents.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json#L53-L60 (the `aws.api#service` trait of `AmazonCloudSearch2013`, lines 53-60 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudSearch Domain",
          "arnNamespace": "cloudsearch",
          "cloudFormationName": "CloudSearchDomain",
          "cloudTrailEventSource": "cloudsearchdomain.amazonaws.com",
          "docId": "cloudsearchdomain-2013-01-01",
          "endpointPrefix": "cloudsearchdomain"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudsearch-domain` |
| sdkId | `CloudSearch Domain` |
| API version | `2013-01-01` |
| CLI namespace | `aws cloudsearchdomain` |
| IAM prefix | `cloudsearch` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudsearch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudsearchdomain/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
