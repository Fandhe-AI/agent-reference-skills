# configure-the-sdk-for-javascript

| Name | Description | Path |
| --- | --- | --- |
| Configuration per service | You can configure the SDK by passing configuration information to a service object. | [global-config-object.md](./global-config-object.md) |
| Set the AWS Region | An AWS Region is a named set of AWS resources in the same geographical area. | [setting-region.md](./setting-region.md) |
| Set credentials | AWS uses credentials to identify who is calling services and whether access to the requested resources is allowed. | [setting-credentials.md](./setting-credentials.md) |
| Set credentials in Node.js | We recommend that new users who are developing locally and are not given a method of authentication by their employer to set up AWS IAM Identity Center. | [setting-credentials-node.md](./setting-credentials-node.md) |
| Using Amazon Cognito Identity | The recommended way to obtain AWS credentials for your browser scripts is to use the Amazon Cognito Identity credentials client CognitoIdentityClient. | [loading-browser-credentials-cognito.md](./loading-browser-credentials-cognito.md) |
| Node.js considerations | Although Node.js code is JavaScript, using the AWS SDK for JavaScript in Node.js can differ from using the SDK in browser scripts. | [node-js-considerations.md](./node-js-considerations.md) |
| Configure maxSockets in Node.js | Configure maxSockets in Node.js. | [node-configuring-maxsockets.md](./node-configuring-maxsockets.md) |
| Reuse connections with keep-alive in Node.js | The default Node.js HTTP/HTTPS agent creates a new TCP connection for every new request. | [node-reusing-connections.md](./node-reusing-connections.md) |
| Configure proxies for Node.js | Install and use a third-party HTTP agent proxy. | [node-configuring-proxies.md](./node-configuring-proxies.md) |
| Register certificate bundles in Node.js | Include a specified set of certificates in your Node.js application. | [node-registering-certs.md](./node-registering-certs.md) |
| Cross-origin resource sharing (CORS) | CORS considerations for users of the SDK for JavaScript. | [cors.md](./cors.md) |
| Bundle with webpack | Bundle web applications using webpack with the SDK for JavaScript. | [webpack.md](./webpack.md) |
