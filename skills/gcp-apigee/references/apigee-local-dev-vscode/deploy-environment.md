---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/deploy-environment
---

# Configure and deploy environments in Cloud Code

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). An environment is a runtime execution context for the API proxies and shared flows you deploy; you must deploy to one or more environments before they can be accessed for testing. In Cloud Code you create an environment folder, edit its JSON configuration files, then deploy it to an Apigee Emulator container.

## Signature / Usage

### Create an environment

Position the cursor over the **environments** folder and click create, or select **Cloud Code: Create Apigee environment**. Enter a name; it must match the name of the environment in your Apigee organization.

### Debug masks (`debugmask.json`)

Mask configurations replace specific data with asterisks in trace and debug output (for example `<description>**********</description>`). Edit the file directly. Fields are described in the REST `DebugMask` resource.

Adapted (not in the official docs): the invalid JSON escape in `"$.store.book[\].author"` (`requestJSONPaths`) and the JSONPath `"$.store.book[].author"` (`responseJSONPaths`) were changed to `"$.store.book[*].author"`, the form used by the third JSONPath entry.

```json
{
  "namespaces": {
    "myco": "https://example.com"
  },
  "requestXPaths": [
    "/myco:Greeting/myco:User"
  ],
  "responseXPaths": [
    "/myco:Greeting/myco:User"
  ],
  "faultXPaths": [
    "/myco:Greeting/myco:User"
  ],
  "requestJSONPaths": [
    "$.store.book[*].author"
  ],
  "responseJSONPaths": [
    "$.store.book[*].author"
  ],
  "faultJSONPaths": [
    "$.store.book[*].author"
  ],
  "variables": [
    "request.header.user-agent",
    "request.formparam.password"
  ]
}
```

### Deployments (`deployments.json`)

Only the API proxies and shared flows listed here are deployed. This includes the `helloworld` API proxy and the `mysharedflow` and `hw-sharedflow` shared flows:

```json
{
  "proxies" : [
     "helloworld"
  ],
  "sharedflows" : [
     "mysharedflow",
     "hw-sharedflow"
  ]
}
```

Service accounts (emulator version 1.9.2 or later): an entry can be an object with `name` and `serviceAccount` instead of a string, for API proxies that depend on a Google service backend. In the next example `helloworld` and `mysharedflow` have service accounts and `healthcheck` and `hw-sharedflow` do not:

```json
{
  "proxies": [
    {
      "name": "helloworld",
      "serviceAccount": "myserviceaccount@myorg.iam.gserviceaccount.com"
    },
    "healthcheck"
  ],
  "sharedflows": [
    {
      "name": "mysharedflow",
      "serviceAccount": "myserviceaccount@myorg.iam.gserviceaccount.com"
    },
    "hw-sharedflow"
  ]
}
```

### Flow hooks (`flowhooks.json`)

Attaches `mysharedflow` to `PreProxyFlowHook` so it runs before an API proxy endpoint executes:

```json
{
  "PreProxyFlowHook": {
    "continueOnError": true,
    "sharedFlow": "mysharedflow",
    "description": "Shared enforced before a proxy endpoint executes."
  }
}
```

### Target servers (`targetservers.json`)

Adds a target server. Reference it by name in a TargetEndpoint HTTPConnection:

```json
[
  {
    "enabled": true,
    "name": "mytargetserver",
    "description": "My first target server",
    "host": "localhost",
    "port": 80
  }
]
```

A target server with mutual TLS using keystores (emulator version 1.9.2 or later):

```json
[
    {
        "name": "mtlsserver",
        "host": "mytargetserver.mydomain",
        "port": 443,
        "enabled": true,
        "protocol": "HTTP",
        "tlsInfo": {
            "enabled": true,
            "clientAuthEnabled": true,
            "keyStore": "mykeystore",
            "keyAlias": "mykeyandcert",
            "trustStore": "mytruststore"
        }
    }
]
```

### Keystores (`keystores.json`)

Requires emulator version 1.9.2 or later. The file has two main elements: `stores` (a map of keystore names and aliases) and `references` (a map of keystore reference names and the associated keystore name). The example shows a keystore `mykeystore` with two aliases:

```json
{
    "stores": {
      "mykeystore": {
        "my-cert-alias": {
          "cert": "/Users/jdoe/testkeys/cert1.pem"
        },
        "my-keycert-alias": {
          "key": "/Users/jdoe/testkeys/key1.pem",
          "cert": "/Users/jdoe/testkeys/cert1.pem"
        }
      }
    }
  }
```

### Deploy an environment

Install the Apigee Emulator first. Position the cursor over the environment folder and click the deploy icon. If several emulator containers run, select one. If a test bundle exists, select it to export with the deployment or choose **Deploy without a test bundle**. A success message shows in the **Output** tab and the deployed applications appear in the Apigee Emulator.

## Options / Props

| Configuration | File | Description |
|---------------|------|-------------|
| Debug masks | `debugmasks.json` | Mask specific data in trace and debug sessions. |
| Deployments | `deployments.json` | Define the API proxies and shared flows in the deployment. |
| Flow hooks | `flowhooks.json` | Attach shared flows so they execute at the same place for all API proxies deployed to the environment. |
| Target servers | `targetservers.json` | Decouple concrete endpoints from target endpoints to support load balancing and failover across backend server instances. |
| Key stores | `keystores.json` | Add TLS support to target endpoints and target servers. |

### Flow hook locations

| Flow hook | Executes |
|-----------|----------|
| `PreProxyFlowHook` | Before an API proxy endpoint executes. |
| `PostProxyFlowHook` | After the API proxy endpoint executes and right before the response is sent to the client. |
| `PreTargetFlowHook` | Before a target endpoint executes. |
| `PostTargetFlowHook` | After the target response executes. |

## Notes

- Corrected from the official docs: the original debug mask fragment is `"requestJSONPaths": [ "$.store.book[\].author" ]` (an invalid JSON escape). The source's `responseJSONPaths` entry `"$.store.book[].author"` is also corrected to `"$.store.book[*].author"`: `[]` is not the `[*]` array wildcard, and the data masking page (https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking, retrieved 2026-11-30) uses `"$.store.book[*].author"` for `requestJSONPaths`, `responseJSONPaths` and `faultJSONPaths`.
- The source names the file `debugmask.json` in headings and prose and `debugmasks.json` in its table; both spellings are kept as written.
- The source's keystore prose mentions the aliases `mycert-alias` and `mykeycert-alias` while the JSON uses `my-cert-alias` and `my-keycert-alias`; the JSON is kept verbatim.
- Permissive: attaching a shared flow to a flow hook has a very broad effect: it executes at the hook's point for every proxy deployed to that environment. The `mtlsserver` example sets `"protocol": "HTTP"` together with `tlsInfo` enabled; it is kept as the source writes it.
- Keystores in local development are used only to test TLS for target backends deployed to the Apigee Emulator. The TLS keys and certs in the keystores must be present in the local file system. Do not commit private keys to source control.
- The deployed revision is incremented each time you deploy the same environment.
- The source also shows the Console / UI wizards and screenshots, and the `<description>**********</description>` masking illustration.
- Distance line: service accounts and Google authentication are covered by `gcp-foundation` and the `gcp-apigee` security pages; shared flow dependency behavior is in `develop-sharedflows.md`.
- Source inconsistency: the source says "When editing the `deployments.json` file, you can associate the API proxy or shared flow with a Google Cloud service account."; the environments overview (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-overview, retrieved 2026-11-30) says for environments with Archive deployment "At this time, Google Authentication using Service Accounts is not supported." See [environments-overview.md](https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-overview).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/deploy-environment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-apigee-emulator.md](./manage-apigee-emulator.md)
- [develop-sharedflows.md](./develop-sharedflows.md)
- [build-test-resources.md](./build-test-resources.md)
- [test.md](./test.md)
