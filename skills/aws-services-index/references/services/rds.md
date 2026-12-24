---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json
---

# Amazon Relational Database Service (`rds`)

## Signature / Usage

- Amazon Relational Database Service (Amazon RDS) is a web service that makes it easier to set up, operate, and scale a relational database in the cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json#L1247-L1253 (the `aws.api#service` trait of `AmazonRDSv19`, lines 1247-1253 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "RDS",
          "arnNamespace": "rds",
          "cloudFormationName": "RDS",
          "cloudTrailEventSource": "rds.amazonaws.com",
          "endpointPrefix": "rds"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `rds` |
| sdkId | `RDS` |
| API version | `2014-10-31` |
| CLI namespace | `aws rds` |
| IAM prefix | `rds` |
| Skill | Covered by `aws-rds-aurora` |
| Guides | API Reference: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/<br>Getting Started Guide: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/rds/service/2014-10-31/rds-2014-10-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/index.html (AWS CLI v2 2.44.7, retrieved 2026-12-23).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-23); other guides for the service may exist.

## Related

- [README](README.md)
