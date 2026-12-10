---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json
---

# Network Flow Monitor (`networkflowmonitor`)

## Signature / Usage

- Network Flow Monitor is a feature of Amazon CloudWatch Network Monitoring that provides visibility into the performance of network flows for your Amazon Web Services workloads, between instances in subnets, as well as to and from Amazon Web Services.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json#L3236-L3240 (the `aws.api#service` trait of `NetworkFlowMonitor`, lines 3236-3240 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "NetworkFlowMonitor",
          "arnNamespace": "networkflowmonitor",
          "cloudTrailEventSource": "networkflowmonitor.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `networkflowmonitor` |
| sdkId | `NetworkFlowMonitor` |
| API version | `2023-04-19` |
| CLI namespace | `aws networkflowmonitor` |
| IAM prefix | `networkflowmonitor` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | API Reference: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkflowmonitor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkflowmonitor/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
