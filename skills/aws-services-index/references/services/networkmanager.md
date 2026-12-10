---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json
---

# AWS Network Manager (`networkmanager`)

## Signature / Usage

- Amazon Web Services enables you to centrally manage your Amazon Web Services Cloud WAN core network and your Transit Gateway network across Amazon Web Services accounts, Regions, and on-premises locations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json#L13060-L13066 (the `aws.api#service` trait of `NetworkManager`, lines 13060-13066 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "NetworkManager",
          "arnNamespace": "networkmanager",
          "cloudFormationName": "NetworkManager",
          "cloudTrailEventSource": "networkmanager.amazonaws.com",
          "endpointPrefix": "networkmanager"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `networkmanager` |
| sdkId | `NetworkManager` |
| API version | `2019-07-05` |
| CLI namespace | `aws networkmanager` |
| IAM prefix | `networkmanager` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | API Reference: https://docs.aws.amazon.com/networkmanager/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkmanager/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
