---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/accessing-aws-services.html
---

# Accessing AWS services with temporary credentials

## Signature / Usage

The result of a successful authentication with an identity pool is a set of AWS credentials. With these credentials, your application can make requests to AWS resources that are protected with IAM authentication. With the various AWS SDKs that you can add to your applications to access identity pools API operations, you can make unauthenticated API requests that produce temporary credentials. Then you can add SDKs for other AWS services to your client and sign requests with those temporary credentials. The IAM permissions granted to your temporary-credentials role must permit the operations that you request from other services.

After you configure your Amazon Cognito credentials provider and retrieve AWS credentials, create an AWS service client. The following are some examples from AWS SDK documentation.

**AWS SDK resources for creating a client**
- [AWS Client configuration](https://docs.aws.amazon.com/sdk-for-cpp/v1/developer-guide/client-config.html) in the AWS SDK for C\+\+ Developer Guide
- [Using the AWS SDK for Go V2 with AWS services](https://docs.aws.amazon.com/sdk-for-go/v2/developer-guide/making-requests.html) in the AWS SDK for Go Developer Guide
- [Configuring HTTP clients](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/http-configuration.html) in the AWS SDK for Java 2.x Developer Guide
- [Creating and calling service objects](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/creating-and-calling-service-objects.html) in the AWS SDK for JavaScript Developer Guide
- [Creating clients](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/clients.html#creating-clients) in the AWS SDK for Python (Boto3) documentation
- [Creating a service client](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/client.html) in the AWS SDK for Rust Developer Guide
- [Using clients](https://docs.aws.amazon.com/sdk-for-swift/latest/developer-guide/using-client-services.html) in the AWS SDK for Swift Developer Guide

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/getting-credentials.html

```javascript
import { S3Client } from "@aws-sdk/client-s3";
import { fromCognitoIdentityPool } from "@aws-sdk/credential-providers";

// Set the region where your identity pool exists (for example, us-east-1 or eu-west-1)
const region = "REGION";

// Attach the credentials provider to your service client
const client = new S3Client({
  region,
  credentials: fromCognitoIdentityPool({
    identityPoolId: "IDENTITY_POOL_ID",
    logins: { // optional tokens, used for authenticated login
      "graph.facebook.com": "FBTOKEN",
      "www.amazon.com": "AMAZONTOKEN",
      "accounts.google.com": "GOOGLETOKEN",
      "appleid.apple.com": "APPLETOKEN"
    },
    clientConfig: { region },
  }),
});

// Credentials are resolved lazily when the client first makes a request.
// To inspect them directly, call the provider and await the result
// (from inside an async function):
const credentials = await client.config.credentials();
const { accessKeyId, secretAccessKey, sessionToken } = credentials;
```

 The credentials provider communicates with Amazon Cognito, retrieving both the unique identifier for authenticated and unauthenticated users as well as temporary, limited-privilege AWS credentials for the AWS Mobile SDK. The retrieved credentials are valid for one hour, and the provider refreshes them when they expire.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/accessing-aws-services.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/accessing-aws-services.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-`; the wording is unchanged.
- Dropped languages: Android, Unity, iOS - Objective-C, iOS - Swift (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/getting-credentials.html (retrieved 2026-12-11): a service client with the identity pool credentials provider.
- Omitted: the SDK for JavaScript v2 example `new AWS.DynamoDB(...)` and its introduction (https://docs.aws.amazon.com/sdk-for-javascript/v2/developer-guide/welcome.html (retrieved 2026-12-12): "The AWS SDK for JavaScript v2 has reached end-of-support.").
- Distinction: this page describes Amazon Cognito identity pools, which exchange user identities for temporary AWS credentials. For IAM roles and policies and AWS STS see the `aws-iam` skill.

## Related

- [README](./README.md)
- [Getting credentials](./getting-credentials.md)
