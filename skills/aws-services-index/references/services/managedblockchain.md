---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/managedblockchain/service/2018-09-24/managedblockchain-2018-09-24.json
---

# Amazon Managed Blockchain (`managedblockchain`)

## Signature / Usage

- Amazon Managed Blockchain is a fully managed service for creating and managing blockchain networks using open-source frameworks.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/managedblockchain/service/2018-09-24/managedblockchain-2018-09-24.json#L3907-L3913 (the `aws.api#service` trait of `TaigaWebService`, lines 3907-3913 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ManagedBlockchain",
          "arnNamespace": "managedblockchain",
          "cloudFormationName": "ManagedBlockchain",
          "cloudTrailEventSource": "managedblockchain.amazonaws.com",
          "endpointPrefix": "managedblockchain"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `managedblockchain` |
| sdkId | `ManagedBlockchain` |
| API version | `2018-09-24` |
| CLI namespace | `aws managedblockchain` |
| IAM prefix | `managedblockchain` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/managed-blockchain/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/managedblockchain/service/2018-09-24/managedblockchain-2018-09-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_managedblockchain.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/managedblockchain/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
