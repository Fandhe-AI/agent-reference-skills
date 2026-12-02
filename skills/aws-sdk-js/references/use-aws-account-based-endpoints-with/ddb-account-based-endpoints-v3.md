---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/ddb-account-based-endpoints-v3.html
---

# Use AWS account-based endpoints with DynamoDB

## Signature / Usage

DynamoDB offers [AWS account-based endpoints](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.SDKOverview.html#Programming.SDKs.endpoints) that can improve performance by using your AWS account ID to streamline request routing.

To take advantage of this feature, you need to use version 3.656.0 or greater of AWS SDK for JavaScript version 3. This account-based endpoints feature is enabled by default in this new version.

If you want to opt out of the account-based routing, you have the following options:

- Configure a DynamoDB service client with the `accountIdEndpointMode` parameter set to `disabled`.
- Set the environment variable `AWS_ACCOUNT_ID_ENDPOINT_MODE` to `disabled`.
- Update the shared AWS config file setting `account_id_endpoint_mode` to `disabled`.

The following snippet is an example of how to disable account-based routing by configuring a DynamoDB service client:

```javascript
const ddbClient = new DynamoDBClient({
  region: "us-west-2",
  accountIdEndpointMode: "disabled" // Disable account ID in the endpoint
});
```

The AWS SDKs and Tools Reference Guide provides more information on the [other configuration options](https://docs.aws.amazon.com/sdkref/latest/guide/feature-account-endpoints.html).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/ddb-account-based-endpoints-v3.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/ddb-account-based-endpoints-v3.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Version: AWS SDK for JavaScript v3 3.656.0 or later is required, and the feature is enabled by default there.
- Boundary: the Amazon DynamoDB here is AWS. Upstash Redis and Google Cloud's NoSQL databases are covered by the `upstash` and `gcp-databases-nosql` skills. The DynamoDB API itself is covered by the `aws-dynamodb` skill.

## Related

- [use-aws-account-based-endpoints-with](./README.md)
