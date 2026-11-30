---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/get-started/publish-api
---

# Tutorial: publish an API to your portal

Publish the Hello World API to the integrated portal in three steps: create an API proxy from an OpenAPI Specification, create an API product, and publish the API to the portal. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Step 1: Create an API proxy from a spec

In Proxy Development > API proxies click Create, choose the proxy template **OpenAPI spec template, Reverse Proxy (most common)**, and save this file:

```text
https://raw.githubusercontent.com/apigee/api-platform-samples/master/default-proxies/helloworld/openapi/mocktarget3.0.yaml
```

Browse to the downloaded file, edit the proxy Description to `API proxy for hello world.`, select all operations in Step 3 Flows, pick the environment in Step 4 Deploy, then Create. Deployment can take a few moments; a green icon in the Status column of Deployments shows the revision is deployed.

### Step 3: Publish the API to your portal

In Distribution > Portals open **My first portal**, click the APIs tab, then **+ API**. To auto-generate API reference documentation from a snapshot of your OpenAPI Specification, select **OpenAPI document**, the **URL** tab, enter `helloworld` as Spec name and paste:

```text
https://raw.githubusercontent.com/apigee/api-platform-samples/master/default-proxies/helloworld/openapi/mocktarget3.0.yaml
```

## Options / Props

### Step 2: API product values

| Field | Value |
|---|---|
| Name | **Hello World** |
| Display Name | **Hello World** |
| Description | **Simple hello world example** |
| Environment | Environment where the API proxy is deployed. |
| Access | **Public** |
| Automatically approve access requests | **Enabled** |
| Quota | (leave blank) |
| Allowed OAuth Scopes | (leave blank) |

### Step 3: Publish settings

| Field | Value |
|---|---|
| API product | **Hello World** |
| Visibility | **Published (listed in the catalog)** |
| Display title | **Hello World** |
| Display image | `home-background.jpg` from Assets (Preview, then Select) |
| API documentation | **OpenAPI document**, Spec name `helloworld`, URL as above |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- In Step 2 add an operation to the product: under Source select API proxy and **Mock-Target-API**, and enter `/` in the Path field. The product Display Name and Description are displayed in the portal by default and can be edited in Step 3. The product is Public with automatic approval and no quota, so the example exposes the proxy to anyone who registers; try it in a disposable organization first.
- Step 4: click Live Portal (or refresh it), open APIs in the top navigation, click the Hello World card to view the API reference documentation and try the API.
- The source also shows the Console steps in detail and a screenshot.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/get-started/publish-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [build-integrated-portal.md](./build-integrated-portal.md)
- [create-api-products.md](./create-api-products.md)
- [api-design-overview.md](./api-design-overview.md)
