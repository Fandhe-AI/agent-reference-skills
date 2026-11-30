---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/test
---

# Test APIs in the Apigee Emulator

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). After you deploy an environment to the Apigee Emulator, find the API proxy endpoint URL and call it with `curl` from the Terminal tab, passing an API key if the API requires one.

## Signature / Usage

### Determine the URL of the API proxy endpoint

When you deploy an environment, the URL of the API proxy endpoint is shown in the **emulators** section under **Active deployments**. The URL is structured as follows; by default host and port (traffic) are `0` and `8998`.

```text
https://0:8998/shopping/cart/addItem
       |_____||____________||______|
          |        |           |
     host+port  basepath    resource
```

### Use curl to test your APIs

```bash
curl 0:8998/helloworld
```

### Authenticate using an API key

If your API requires API key based authentication, build and export the API product, developer and developer app test resources, click **Active developer apps** in **Active test resources** of the Apigee Emulator and copy the `consumerKey` value (without the quotes). Pass the key as your API requires, for example in the `apikey` query parameter:

Adapted (not in the official docs): the docs' sample key value is replaced with the placeholder `API_KEY` so no key-like value is pasted.

```bash
curl 0:8998/helloworld?apikey=API_KEY
```

## Notes

- Adapted from the official docs: the original fragment is `curl 0:8998/helloworld?apikey=ZQA5euYtNeJ7ZCGCJMpvd6F2BZOmxOzY` (a sample key). Use the `consumerKey` of your own exported developer app.
- You define the port when installing the Apigee Emulator, and the base path and resource when developing your API proxy.
- You may need to build and export test resources (API products, developers, apps) first; see `build-test-resources.md`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/test (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [build-test-resources.md](./build-test-resources.md)
- [deploy-environment.md](./deploy-environment.md)
- [manage-apigee-emulator.md](./manage-apigee-emulator.md)
