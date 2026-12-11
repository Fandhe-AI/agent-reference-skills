---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json
---

# AWS Service Catalog (`service-catalog`)

## Signature / Usage

- [Service Catalog](http://aws.amazon.com/servicecatalog) enables organizations to create and manage catalogs of IT services that are approved for Amazon Web Services.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json#L308-L315 (the `aws.api#service` trait of `AWS242ServiceCatalogService`, lines 308-315 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Service Catalog",
          "arnNamespace": "servicecatalog",
          "cloudFormationName": "ServiceCatalog",
          "cloudTrailEventSource": "servicecatalog.amazonaws.com",
          "docId": "servicecatalog-2015-12-10",
          "endpointPrefix": "servicecatalog"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `service-catalog` |
| sdkId | `Service Catalog` |
| API version | `2015-12-10` |
| CLI namespace | `aws servicecatalog` |
| IAM prefix | `servicecatalog` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | API Reference: https://docs.aws.amazon.com/servicecatalog/latest/APIReference/<br>Administrator Guide: https://docs.aws.amazon.com/servicecatalog/latest/adminguide/<br>User Guide: https://docs.aws.amazon.com/servicecatalog/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-catalog.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
