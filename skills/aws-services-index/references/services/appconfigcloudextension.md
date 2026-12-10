---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigcloudextension/service/2024-10-09/appconfigcloudextension-2024-10-09.json
---

# AWS AppConfig Cloud Extension (`appconfigcloudextension`)

## Signature / Usage

- Serves AWS AppConfig configurations and feature flags from a local cache through the AWS Cloud Extensions runtime.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigcloudextension/service/2024-10-09/appconfigcloudextension-2024-10-09.json#L128-L131 (the `aws.api#service` trait of `AppConfig`, lines 128-131 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "AppConfigCloudExtension",
          "endpointPrefix": "appconfigcloudextension"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `appconfigcloudextension` |
| sdkId | `AppConfigCloudExtension` |
| API version | `2024-10-09` |
| CLI namespace | `aws appconfigcloudextension` |
| IAM prefix | `appconfig` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigcloudextension/service/2024-10-09/appconfigcloudextension-2024-10-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name. The prefix `appconfig` is the model's SigV4 signing name, and its section lists actions named like operations of this model.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appconfigcloudextension/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
