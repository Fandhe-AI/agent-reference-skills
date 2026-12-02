---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/enforcing-tls.html
---

# Enforce a minimum TLS version

## Signature / Usage

To add increased security when communicating with AWS services, configure the AWS SDK for JavaScript to use TLS 1.2 or later.

Transport Layer Security (TLS) is a protocol used by web browsers and other applications to ensure the privacy and integrity of data exchanged over a network.

> [!IMPORTANT]
> As of June 10, 2024, we [announced](https://aws.amazon.com/blogs/security/faster-aws-cloud-connections-with-tls-1-3/) that TLS 1.3 is available on AWS service API endpoints across each of the AWS Regions. The AWS SDK for JavaScript v3 does not negotiate the TLS version itself. Instead, it uses the TLS version determined by Node.js, which is configurable via `https.Agent`. AWS recommends using the current Active LTS version of Node.js.

### Verify and enforce TLS in Node.js

When you use the AWS SDK for JavaScript with Node.js, the underlying Node.js security layer is used to set the TLS version.

Node.js 12.0.0 and later use a minimum version of OpenSSL 1.1.1b, which supports TLS 1.3. Node.js defaults to use TLS 1.3 when available. You can explicitly specify a different version if required.

#### Verify the version of OpenSSL and TLS

To get the version of OpenSSL used by Node.js on your computer, run the following command.

```sh
node -p process.versions
```

The version of OpenSSL in the list is the version used by Node.js, as shown in the following example.

```
openssl: '1.1.1b'
```

To get the version of TLS used by Node.js on your computer, start the Node shell and run the following commands, in order.

```javascript
> var tls = require("tls");
> var tlsSocket = new tls.TLSSocket();
> tlsSocket.getProtocol();
```

The last command outputs the TLS version, as shown in the following example.

```
'TLSv1.3'
```

Node.js defaults to use this version of TLS, and tries to negotiate another version of TLS if a call is not successful.

#### Checking Minimum and Maximum Supported TLS Versions

Developers can check the minimum and maximum supported TLS versions in Node.js using the following script:

```javascript
import tls from "tls";
console.log("Supported TLS versions:", tls.DEFAULT_MIN_VERSION + " to " + tls.DEFAULT_MAX_VERSION);
```

The last command outputs the default minimum and maximum TLS version, as shown in the following example.

```
Supported TLS versions: TLSv1.2 to TLSv1.3
```

#### Enforce a minimum version of TLS

Node.js negotiates a version of TLS when a call fails. You can enforce the minimum allowable TLS version during this negotiation, either when running a script from the command line or per request in your JavaScript code.

To specify the minimum TLS version from the command line, you must use Node.js version 11.4.0 or later. To install a specific Node.js version, first install Node Version Manager (nvm) using the steps found at [Node version manager installing and updating](https://github.com/nvm-sh/nvm#installing-and-updating). Then run the following commands to install and use a specific version of Node.js.

```sh
nvm install 11
nvm use 11
```

##### Enforce TLS 1.2

To enforce that TLS 1.2 is the minimum allowable version, specify the `--tls-min-v1.2` argument when running your script, as shown in the following example.

```sh
node --tls-min-v1.2 {{yourScript}}.js
```

To specify the minimum allowable TLS version for a specific request in your JavaScript code, use the `minVersion` parameter to specify the protocol, as shown in the following example.

```javascript
import https from "https";
import { NodeHttpHandler } from "@smithy/node-http-handler";
import { DynamoDBClient } from "@aws-sdk/client-dynamodb";

const client = new DynamoDBClient({
    region: "us-west-2",
    requestHandler: new NodeHttpHandler({
        httpsAgent: new https.Agent(
            {
                minVersion: 'TLSv1.2'
            }
        )
    })
});
```

##### Enforce TLS 1.3

To enforce that TLS 1.3 is the minimum allowable version, specify the `--tls-min-v1.3` argument when running your script, as shown in the following example.

```sh
node --tls-min-v1.3 {{yourScript}}.js
```

To specify the minimum allowable TLS version for a specific request in your JavaScript code, use the `minVersion` parameter to specify the protocol, as shown in the following example.

```javascript
import https from "https";
import { NodeHttpHandler } from "@smithy/node-http-handler";
import { DynamoDBClient } from "@aws-sdk/client-dynamodb";

const client = new DynamoDBClient({
    region: "us-west-2",
    requestHandler: new NodeHttpHandler({
        httpsAgent: new https.Agent(
            {
                minVersion: 'TLSv1.3'
            }
        )
    })
});
```

### Verify and enforce TLS in a browser script

When you use the SDK for JavaScript in a browser script, browser settings control the version of TLS that is used. The version of TLS used by the browser cannot be discovered or set by script and must be configured by the user. To verify and enforce the version of TLS used in a browser script, refer to the instructions for your specific browser.

#### Microsoft Internet Explorer

1. Open **Internet Explorer**.

1. From the menu bar, choose **Tools** - **Internet Options** - **Advanced** tab.

1. Scroll down to **Security** category, manually check the option box for **Use TLS 1.2**.

1. Click **OK**.

1. Close your browser and restart Internet Explorer.

#### Microsoft Edge

1. In the Windows menu search box, type {{Internet options}}.

1. Under **Best match**, click **Internet Options**.

1. In the **Internet Properties** window, on the **Advanced** tab, scroll down to the **Security** section.

1. Check the **User TLS 1.2** checkbox.

1. Click **OK**.

#### Google Chrome

1. Open **Google Chrome**.

1. Click **Alt F** and select **Settings**.

1. Scroll down and select **Show advanced settings...**.

1. Scroll down to the **System** section and click on **Open proxy settings...**.

1. Select the **Advanced** tab.

1. Scroll down to **Security** category, manually check the option box for **Use TLS 1.2**.

1. Click **OK**.

1. Close your browser and restart Google Chrome.

#### Mozilla Firefox

1. Open **Firefox**.

1. In the address bar, type **about:config** and press Enter.

1. In the **Search** field, enter **tls**. Find and double-click the entry for **security.tls.version.min**.

1. Set the integer value to 3 to force protocol of TLS 1.2 to be the default.

1. Click **OK**.

1. Close your browser and restart Mozilla Firefox.

#### Apple Safari

There are no options for enabling SSL protocols. If you are using Safari version 7 or greater, TLS 1.2 is automatically enabled.

### Retrieving TLS Version in AWS SDK for JavaScript v3 Requests

You can log the TLS version used in an AWS SDK request with the following script:

Adapted (not in the official docs): the source creates a standalone `new tls.TLSSocket()` that is never connected, so its `getProtocol()` cannot report the protocol negotiated by the SDK request. This version logs the protocol of the socket the SDK actually opens, through a custom `https.Agent`.

```javascript
import { S3Client, ListBucketsCommand } from "@aws-sdk/client-s3";
import { NodeHttpHandler } from "@smithy/node-http-handler";
import https from "https";

class LoggingAgent extends https.Agent {
  createConnection(options, callback) {
    const socket = super.createConnection(options, callback);
    socket.on("secureConnect", () => {
      console.log(`Using TLS version: ${socket.getProtocol()}`);
    });
    return socket;
  }
}

const client = new S3Client({
  region: "us-east-1",
  requestHandler: new NodeHttpHandler({ httpsAgent: new LoggingAgent() }),
});

await client.send(new ListBucketsCommand({}));
```

The last command outputs the TLS version in use, as shown in the following example.

```
Using TLS version: TLSv1.3
```

### Infrastructure Security for this AWS Product or Service

This AWS product or service uses managed services, and therefore is protected by the AWS global network security. For information about AWS security services and how AWS protects infrastructure, see [AWS Cloud Security](https://aws.amazon.com/security/). To design your AWS environment using the best practices for infrastructure security, see [Infrastructure Protection](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/infrastructure-protection.html) in *Security Pillar AWS Well‐Architected Framework*.

You use AWS published API calls to access this AWS Product or Service through the network. Clients must support the following:
- Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3.
- Cipher suites with perfect forward secrecy (PFS) such as DHE (Ephemeral Diffie-Hellman) or ECDHE (Elliptic Curve Ephemeral Diffie-Hellman). Most modern systems such as Java 7 and later support these modes.

Additionally, requests must be signed by using an access key ID and a secret access key that is associated with an IAM principal. Or you can use the [AWS Security Token Service](https://docs.aws.amazon.com/STS/latest/APIReference/Welcome.html) (AWS STS) to generate temporary security credentials to sign requests.

This AWS product or service follows the [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) through the specific Amazon Web Services (AWS) services it supports. For AWS service security information, see the [AWS service security documentation page](https://docs.aws.amazon.com/security/?id=docs_gateway#aws-security) and [AWS services that are in scope of AWS compliance efforts by compliance program](https://aws.amazon.com/compliance/services-in-scope/).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/enforcing-tls.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/enforcing-tls.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/infrastructure-security.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/infrastructure-security.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10): merged as "Infrastructure Security for this AWS Product or Service" (decision 2026-12-02).
- Mechanical change: the source's tabbed sections (Enforce TLS 1.2 / Enforce TLS 1.3 and the browser list) are written as consecutive headings, and the separator lines `------` and the tab markers are removed; the text under each tab is unchanged.
- Source inconsistency: the page tells readers that the `--tls-min-v1.2` option needs "Node.js version 11.4.0 or later" and shows `nvm install 11` / `nvm use 11`, while the Important note at the top of the same page says "AWS recommends using the current Active LTS version of Node.js". Both are kept as written.
- Adapted from the official docs: the "Retrieving TLS Version" script now logs `getProtocol()` of the socket opened by the SDK request (custom `https.Agent` passed through `NodeHttpHandler`; the package `@smithy/node-http-handler` must be resolvable from your project). The source created an unconnected `tls.TLSSocket`, which cannot show the protocol negotiated by a request. The same limitation applies to the Node shell check under "Verify the version of OpenSSL and TLS"; it is kept as written.
- Caution: in the first TLS-version check, the standalone `tls.TLSSocket` is never connected, so its value is not a negotiated protocol of a real connection; to observe the protocol of an actual connection, use the `https.Agent` based script in "Retrieving TLS Version".
- The minimum-version examples (`--tls-min-v1.2`, `--tls-min-v1.3`, `minVersion`) only raise the floor; do not set options that disable certificate verification.
- Boundary: the TLS settings here are for the AWS SDK for JavaScript on Node.js and browsers. Cloudflare Workers and Google Cloud security settings are covered by the `cloudflare-workers` and `gcp-security` skills.

## Related

- [security](./README.md)
- [Identity and Access Management](./security-iam.md)
