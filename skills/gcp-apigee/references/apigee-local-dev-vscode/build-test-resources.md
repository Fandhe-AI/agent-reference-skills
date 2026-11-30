---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/build-test-resources
---

# Build and export test resources

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Before you test APIs locally you may need a set of test resources (API products, developers, apps, key value maps) that represent resources in your Apigee organization. Create a test bundle, edit its JSON files, then export it to the Apigee Emulator.

## Signature / Usage

### Create a test bundle

Position the cursor over the **test data** folder and click create, or select **Cloud Code: Create Apigee test bundle**. Enter a unique name. Each resource file has a configuration wizard icon, or you can edit the JSON file directly.

### Define API products (`products.json`)

Defines `myapiproduct` containing the `helloworld` API proxy. Field descriptions are in the REST resource `ApiProduct`.

```json
[
  {
    "apiResources": [
      "/",
      "/*",
      "/**"
    ],
    "quota": "100",
    "quotaInterval": "1",
    "quotaTimeUnit": "minute",
    "name": "myapiproduct",
    "displayName": "My first API product",
    "proxies": [
      "helloworld"
    ]
  }
]
```

### Register developers (`developers.json`)

Field descriptions are in the REST resource `Developer`.

```json
[
  {
    "email": "ahamilton@example.com",
    "userName": "ahamilton",
    "firstName": "Alex",
    "lastName": "Hamilton"
  }
]
```

### Register developer apps (`developerapps.json`)

Registers the developer app `myapp` for `ahamilton@example.com` and associates the `myapiproduct` API product defined above. Field descriptions are in the REST resource `DeveloperApp`.

Adapted (not in the official docs): the `apiProducts` entry is changed from `myproduct` to `myapiproduct`, the API product defined in `products.json` above.

```json
[
  {
    "attributes": [
      {
        "name": "sample_attribute_0",
        "value": "sample_attribute_value_0"
      }
    ],
    "developerEmail": "ahamilton@example.com",
    "name": "myapp",
    "callbackUrl": "",
    "keyExpiresIn": "",
    "apiProducts": [
      "myapiproduct"
    ]
  }
]
```

### Define key value maps (`maps.json`)

Defines the `mykvm` encrypted KVM. Field descriptions are in the REST resource `KeyValueMap`.

```json
[
  {
    "name": "mykvm",
    "encrypted": true
  }
]
```

### Export test resources to the Apigee Emulator

Position the cursor over the test bundle and click the export icon. If multiple emulator containers are running, select the target container. The active test resources appear in the Apigee Emulator; view them to get values such as the API key, which is generated automatically and included in the developer app test resource.

## Options / Props

| Test resource | File | Description |
|---------------|------|-------------|
| API products | `products.json` | Bundle APIs and make them available to developers. |
| Developers | `developers.json` | Register the developers that access your APIs. |
| Developer apps | `developerapps.json` | Register apps to control access to your APIs. |
| Key value maps | `maps.json` | Key value maps (KVMs) used by APIs to store data for retrieval at runtime. |

## Notes

- Define API products and register developers before you register a developer app (recommended by the source).
- Field details: REST resources at https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.apiproducts, https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.developers, https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.developers.apps and https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.keyvaluemaps.
- The `products.json` example has `apiResources` `/`, `/*` and `/**`, which matches every path of the listed proxy.
- The source also shows the Console / UI wizard click-paths and screenshots.
- Distance line: API products, developers and apps in a real organization are covered by the API product pages of `gcp-apigee` and its machine-generated REST pages.
- Corrected from the official docs: `"apiProducts": ["myproduct"]` in `developerapps.json`. The source "defines the `myapiproduct` API product" but the developer app example "associates `myproduct`", which is not defined in the bundle, so the app is associated with `myapiproduct` instead.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/build-test-resources (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [test.md](./test.md)
- [manage-apigee-emulator.md](./manage-apigee-emulator.md)
- [deploy-environment.md](./deploy-environment.md)
