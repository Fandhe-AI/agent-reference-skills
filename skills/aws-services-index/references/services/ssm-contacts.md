---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json
---

# AWS Systems Manager Incident Manager Contacts (`ssm-contacts`)

## Signature / Usage

- Systems Manager Incident Manager is an incident management console designed to help users mitigate and recover from incidents affecting their Amazon Web Services-hosted applications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json#L4021-L4027 (the `aws.api#service` trait of `SSMContacts`, lines 4021-4027 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SSM Contacts",
          "arnNamespace": "ssm-contacts",
          "cloudFormationName": "SSMContacts",
          "cloudTrailEventSource": "ssmcontacts.amazonaws.com",
          "endpointPrefix": "ssm-contacts"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `ssm-contacts` |
| sdkId | `SSM Contacts` |
| API version | `2021-05-03` |
| CLI namespace | `aws ssm-contacts` |
| IAM prefix | `ssm-contacts` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-contacts/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
