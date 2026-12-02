# migrate-to-v3

| Name | Description | Path |
| --- | --- | --- |
| Client constructors | This list is indexed by v2 config parameters. | [migrate-client-constructors.md](./migrate-client-constructors.md) |
| Credential providers | In v2, the SDK for JavaScript provides a list of credential providers to choose from, as well as a credentials provider chain, available by default on Node.js, that tries to load credentials from various sources. | [migrate-credential-providers.md](./migrate-credential-providers.md) |
| Amazon S3 considerations | In v2, the Amazon S3 client contains an `upload()` operation that supports uploading large objects with multipart upload. | [migrate-s3.md](./migrate-s3.md) |
| DynamoDB document client | In v2, you can use the `AWS.DynamoDB.DocumentClient` class to call DynamoDB APIs with native JavaScript types like Array, Number, and Object. | [migrate-dynamodb-doc-client.md](./migrate-dynamodb-doc-client.md) |
| Waiters and signers | This page describes the usage of waiters and signers in the AWS SDK for JavaScript v3. | [migrate-waiters-signers.md](./migrate-waiters-signers.md) |
| Notes on specific service clients | Lambda invocations response type differs in v2 and v3. | [migrate-service-client-notes.md](./migrate-service-client-notes.md) |
