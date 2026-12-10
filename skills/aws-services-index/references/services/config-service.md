---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json
---

# AWS Config (`config-service`)

## Signature / Usage

- Config provides a way to keep track of the configurations of all the Amazon Web Services resources associated with your Amazon Web Services account.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json#L17321-L17328 (the `aws.api#service` trait of `StarlingDoveService`, lines 17321-17328 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Config Service",
          "arnNamespace": "config",
          "cloudFormationName": "Config",
          "cloudTrailEventSource": "configservice.amazonaws.com",
          "docId": "config-2014-11-12",
          "endpointPrefix": "config"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `config-service` |
| sdkId | `Config Service` |
| API version | `2014-11-12` |
| CLI namespace | `aws configservice` |
| IAM prefix | `config` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | API Reference: https://docs.aws.amazon.com/config/latest/APIReference/<br>Developer Guide: https://docs.aws.amazon.com/config/latest/developerguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/configservice/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
