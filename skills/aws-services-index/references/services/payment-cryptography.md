---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json
---

# Payment Cryptography Control Plane (`payment-cryptography`)

## Signature / Usage

- Amazon Web Services Payment Cryptography Control Plane APIs manage encryption keys for use during payment-related cryptographic operations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json#L4030-L4035 (the `aws.api#service` trait of `PaymentCryptographyControlPlane`, lines 4030-4035 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Payment Cryptography",
          "arnNamespace": "payment-cryptography",
          "endpointPrefix": "controlplane.payment-cryptography",
          "cloudFormationName": "PaymentCryptography"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `payment-cryptography` |
| sdkId | `Payment Cryptography` |
| API version | `2021-09-14` |
| CLI namespace | `aws payment-cryptography` |
| IAM prefix | `payment-cryptography` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/payment-cryptography/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
