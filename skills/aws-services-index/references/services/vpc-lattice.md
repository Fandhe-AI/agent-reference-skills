---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json
---

# Amazon VPC Lattice (`vpc-lattice`)

## Signature / Usage

- Amazon VPC Lattice is a fully managed application networking service that you use to connect, secure, and monitor all of your services across multiple accounts and virtual private clouds (VPCs).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json#L7065-L7070 (the `aws.api#service` trait of `MercuryControlPlane`, lines 7065-7070 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "VPC Lattice",
          "arnNamespace": "vpc-lattice",
          "cloudFormationName": "VpcLattice",
          "cloudTrailEventSource": "vpc-lattice.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `vpc-lattice` |
| sdkId | `VPC Lattice` |
| API version | `2022-11-30` |
| CLI namespace | `aws vpc-lattice` |
| IAM prefix | `vpc-lattice` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | API Reference: https://docs.aws.amazon.com/vpc-lattice/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/vpc-lattice/latest/ug/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/vpc-lattice/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
