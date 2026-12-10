---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json
---

# Amazon CloudWatch Application Insights (`application-insights`)

## Signature / Usage

- Amazon CloudWatch Application Insights is a service that helps you detect common problems with your applications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json#L1706-L1712 (the `aws.api#service` trait of `EC2WindowsBarleyService`, lines 1706-1712 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Application Insights",
          "arnNamespace": "applicationinsights",
          "cloudFormationName": "ApplicationInsights",
          "cloudTrailEventSource": "applicationinsights.amazonaws.com",
          "endpointPrefix": "applicationinsights"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `application-insights` |
| sdkId | `Application Insights` |
| API version | `2018-11-25` |
| CLI namespace | `aws application-insights` |
| IAM prefix | `applicationinsights` |
| Skill | Not yet covered (planned: `aws-observability`) |
| Guides | API Reference: https://docs.aws.amazon.com/cloudwatch/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/application-insights/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
