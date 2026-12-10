---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json
---

# AWS SSM-GUIConnect (`ssm-guiconnect`)

## Signature / Usage

- Systems Manager GUI Connect, a component of Fleet Manager, lets you connect to your Window Server-type Amazon Elastic Compute Cloud (Amazon EC2) instances using the Remote Desktop Protocol (RDP).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json#L442-L445 (the `aws.api#service` trait of `SSMGuiConnect`, lines 442-445 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SSM GuiConnect",
          "arnNamespace": "ssm-guiconnect"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `ssm-guiconnect` |
| sdkId | `SSM GuiConnect` |
| API version | `2021-05-01` |
| CLI namespace | `aws ssm-guiconnect` |
| IAM prefix | `ssm-guiconnect` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-guiconnect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-guiconnect/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
