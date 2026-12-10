---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf/service/2015-08-24/waf-2015-08-24.json
---

# AWS WAF (`waf`)

## Signature / Usage

- For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf/service/2015-08-24/waf-2015-08-24.json#L269-L275 (the `aws.api#service` trait of `AWSWAF_20150824`, lines 269-275 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "WAF",
          "arnNamespace": "waf",
          "cloudFormationName": "WAF",
          "cloudTrailEventSource": "waf.amazonaws.com",
          "endpointPrefix": "waf"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `waf` |
| sdkId | `WAF` |
| API version | `2015-08-24` |
| CLI namespace | `aws waf` |
| IAM prefix | `waf` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf/service/2015-08-24/waf-2015-08-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_waf.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/waf/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
