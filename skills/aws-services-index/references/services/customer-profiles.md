---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/customer-profiles/service/2020-08-15/customer-profiles-2020-08-15.json
---

# Amazon Connect Customer Profiles (`customer-profiles`)

## Signature / Usage

- Connect Customer Customer Profiles is a unified customer profile for your contact center that has pre-built connectors powered by AppFlow that make it easy to combine customer information from third party applications, such as Salesforce (CRM), ServiceNow (ITSM), and your enterprise resource planning (ERP), with contact history from your Connect Customer contact center.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/customer-profiles/service/2020-08-15/customer-profiles-2020-08-15.json#L4352-L4358 (the `aws.api#service` trait of `CustomerProfiles_20200815`, lines 4352-4358 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Customer Profiles",
          "arnNamespace": "profile",
          "cloudFormationName": "CustomerProfiles",
          "cloudTrailEventSource": "profile.amazonaws.com",
          "endpointPrefix": "profile"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `customer-profiles` |
| sdkId | `Customer Profiles` |
| API version | `2020-08-15` |
| CLI namespace | `aws customer-profiles` |
| IAM prefix | `profile` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/customer-profiles/service/2020-08-15/customer-profiles-2020-08-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_customer-profiles.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/customer-profiles/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
