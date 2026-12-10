---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json
---

# Amazon Managed Grafana (`grafana`)

## Signature / Usage

- Amazon Managed Grafana is a fully managed and secure data visualization service that you can use to instantly query, correlate, and visualize operational metrics, logs, and traces from multiple sources.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json#L49-L54 (the `aws.api#service` trait of `AWSGrafanaControlPlane`, lines 49-54 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "grafana",
          "arnNamespace": "grafana",
          "cloudFormationName": "Grafana",
          "cloudTrailEventSource": "grafana.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `grafana` |
| sdkId | `grafana` |
| API version | `2020-08-18` |
| CLI namespace | `aws grafana` |
| IAM prefix | `grafana` |
| Skill | Not yet covered (planned: `aws-observability`) |
| Guides | API Reference: https://docs.aws.amazon.com/grafana/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/grafana/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/grafana/service/2020-08-18/grafana-2020-08-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_grafana.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/grafana/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
