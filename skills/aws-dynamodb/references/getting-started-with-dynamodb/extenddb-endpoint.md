---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Endpoint.html
---

# Connecting your application

## Signature / Usage

Set the endpoint URL to `http://localhost:18080` and set any AWS Region. The following example lists the tables in `extenddb-dev` with the AWS CLI:

```
AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE \
AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY \
aws dynamodb list-tables --region us-east-1 --endpoint-url http://localhost:18080
```

In the preceding command:

`AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`  
The seeded AWS example credential.

`--region`  
Can be any value, because `extenddb-dev` does not validate the Region.

`--endpoint-url`  
The local endpoint, `http://localhost:18080`.

For AWS SDK code examples that use an endpoint override, see [Running the code examples in this Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CodeSamples.html). Replace the localhost port in each example with `18080`, and use a credential that `extenddb-dev` accepts.

### ExtendDB behavior differences from DynamoDB

For a complete list of the behavior differences between ExtendDB and the Amazon DynamoDB web service, see [Differences from DynamoDB](https://github.com/ExtendDB/extenddb/blob/main/docs/differences-from-dynamodb.md) on the GitHub website.

The `extenddb-dev` image is for local development and continuous integration only. It serves plain HTTP and grants every holder of a seeded credential full access to every table. For a durable deployment with TLS and access control, download the `extenddb-postgres` deployment image from the [Docker Hub website](https://hub.docker.com/r/extenddb/extenddb-postgres).

For source code and the issue tracker, see [ExtendDB on the GitHub website](https://github.com/ExtendDB/extenddb).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Endpoint.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Endpoint.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Differences.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Differences.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "ExtendDB behavior differences from DynamoDB" (decision 2026-12-02).
- Caution: `AKIAIOSFODNN7EXAMPLE` and `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` are the AWS documentation example credential seeded by `extenddb-dev`; they are not real AWS credentials, and the merged Behavior differences section says that `extenddb-dev` is for local development and continuous integration only.

## Related

- [getting-started-with-dynamodb](./README.md)
- [extenddb-starting](./extenddb-starting.md)
- [extenddb-credentials](./extenddb-credentials.md)
- [dynamodblocal-downloadingandrunning](./dynamodblocal-downloadingandrunning.md)
