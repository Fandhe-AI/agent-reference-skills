---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Credentials.html
---

# Signing requests

## Signature / Usage

`extenddb-dev` verifies every request with AWS Signature Version 4 (SigV4). The downloadable version of DynamoDB does not. AWS SDKs and the AWS CLI sign requests automatically after you configure credentials.

On every start, `extenddb-dev` seeds and prints the documented AWS example credential:

```
Access key ID:     AKIAIOSFODNN7EXAMPLE
Secret access key: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
```

Sign requests with this pair. To add one more credential, pass the `EXTENDDB_DEV_ACCESS_KEY_ID` and `EXTENDDB_DEV_SECRET_ACCESS_KEY` environment variables to the container. The access key ID must start with `AKIA`, and the example pair keeps working alongside it.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Credentials.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Credentials.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: `AKIAIOSFODNN7EXAMPLE` and `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` are the AWS documentation example credential that the page says `extenddb-dev` seeds on every start; use them only against a local `extenddb-dev` (the Setting up ExtendDB section of the Starting page says the image is for local development and continuous integration only), never as real AWS credentials.

## Related

- [getting-started-with-dynamodb](./README.md)
- [extenddb-starting](./extenddb-starting.md)
- [extenddb-endpoint](./extenddb-endpoint.md)
