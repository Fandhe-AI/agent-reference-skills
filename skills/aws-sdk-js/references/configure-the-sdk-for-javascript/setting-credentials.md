---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-credentials.html
---

# Set credentials

## Signature / Usage

AWS uses credentials to identify who is calling services and whether access to the requested resources is allowed.

Whether running in a web browser or in a Node.js server, your JavaScript code must obtain valid credentials before it can access services through the API. Credentials can be set per service, by passing credentials directly to a service object.

There are several ways to set credentials that differ between Node.js and JavaScript in web browsers. The topics in this section describe how to set credentials in Node.js or web browsers. In each case, the options are presented in recommended order.

### Best practices for credentials

Properly setting credentials ensures that your application or browser script can access the services and resources needed while minimizing exposure to security issues that may impact mission critical applications or compromise sensitive data.

An important principle to apply when setting credentials is to always grant the least privilege required for your task. It's more secure to provide minimal permissions on your resources and add further permissions as needed, rather than provide permissions that exceed the least privilege and, as a result, be required to fix security issues you might discover later. For example, unless you have a need to read and write individual resources, such as objects in an Amazon S3 bucket or a DynamoDB table, set those permissions to read only.

Snippet taken from https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/loading-browser-credentials-cognito.html

```javascript
// Import required AWS SDK clients and command for Node.js
import {S3Client} from "@aws-sdk/client-s3";
import {fromCognitoIdentityPool} from "@aws-sdk/credential-providers";

const REGION = {{AWS_REGION}};

const s3Client = new S3Client({
  region: REGION,
  credentials: fromCognitoIdentityPool({
    clientConfig: { region: REGION }, // Configure the underlying CognitoIdentityClient.
    identityPoolId: '{{IDENTITY_POOL_ID}}',
    logins: {
            // Optional tokens, used for authenticated login.
        },
  })
});
```

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-credentials.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-credentials.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Snippet taken from https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/loading-browser-credentials-cognito.html (retrieved 2026-12-02): it shows how a client is given credentials (here fromCognitoIdentityPool), which is what this page is about.

## Related

- [configure-the-sdk-for-javascript](./README.md)
- [Set the AWS Region](./setting-region.md)
- [Set credentials in Node.js](./setting-credentials-node.md)
- [SDK authentication with AWS](../get-started/getting-your-credentials.md)
