---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json
---

# AWS Network Firewall (`network-firewall`)

## Signature / Usage

- This is the API Reference for Network Firewall.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json#L9537-L9543 (the `aws.api#service` trait of `NetworkFirewall_20201112`, lines 9537-9543 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Network Firewall",
          "arnNamespace": "network-firewall",
          "cloudFormationName": "NetworkFirewall",
          "cloudTrailEventSource": "networkfirewall.amazonaws.com",
          "endpointPrefix": "network-firewall"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `network-firewall` |
| sdkId | `Network Firewall` |
| API version | `2020-11-12` |
| CLI namespace | `aws network-firewall` |
| IAM prefix | `network-firewall` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | API Reference: https://docs.aws.amazon.com/network-firewall/latest/APIReference/<br>Developer Guide: https://docs.aws.amazon.com/network-firewall/latest/developerguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/network-firewall/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
