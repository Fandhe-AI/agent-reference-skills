---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json
---

# AWS Parallel Computing Service (`pcs`)

## Signature / Usage

- Parallel Computing Service (PCS) is a managed service that makes it easier for you to run and scale your high performance computing (HPC) workloads, and build scientific and engineering models on Amazon Web Services using Slurm.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json#L24-L27 (the `aws.api#service` trait of `AWSParallelComputingService`, lines 24-27 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "PCS",
          "arnNamespace": "pcs"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `pcs` |
| sdkId | `PCS` |
| API version | `2023-02-10` |
| CLI namespace | `aws pcs` |
| IAM prefix | `pcs` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pcs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pcs/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
