---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json
---

# Amazon CloudWatch Network Monitor (`networkmonitor`)

## Signature / Usage

- Amazon CloudWatch Network Monitor is an Amazon Web Services active network monitoring service that identifies if a network issues exists within the Amazon Web Services network or your own company network.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json#L1161-L1166 (the `aws.api#service` trait of `NetworkMonitor`, lines 1161-1166 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "NetworkMonitor",
          "arnNamespace": "networkmonitor",
          "cloudFormationName": "NetworkMonitor",
          "cloudTrailEventSource": "networkmonitor.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `networkmonitor` |
| sdkId | `NetworkMonitor` |
| API version | `2023-08-01` |
| CLI namespace | `aws networkmonitor` |
| IAM prefix | `networkmonitor` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmonitor/service/2023-08-01/networkmonitor-2023-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmonitor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkmonitor/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
