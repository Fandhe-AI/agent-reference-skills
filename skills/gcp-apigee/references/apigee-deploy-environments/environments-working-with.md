---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-working-with
---

# Working with Environments

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). An environment is an isolated area within an organization where API proxies are created and deployed. This page covers creating, editing, deleting environments and configuring forward proxying with the UI or the Apigee API.

## Signature / Usage

### Create an environment with the Apigee API

Most steps trigger long-running operations that can take several minutes.

1. Create the environment with the Create environments API.
2. Attach it to the runtime instance with the Instances attachment API.
3. Create an environment group if needed (Create environment groups API).
4. Attach the environment to the group (Environment group attachment API) so its proxies are routable via the group's hostnames.

### Disable or enable forward proxying for a target endpoint

To bypass the environment's forward proxy for a specific target, set this property in the TargetEndpoint:

```text
<Property name="use.proxy">false</Property>
```

Set `use.proxy` to "true" for any TargetEndpoint that should go through an HTTP forward proxy:

```text
<Property name="use.proxy">true</Property>
```

## Options / Props

### Environment name rules

| Rule | Value |
|------|-------|
| Length | 2 to 32 characters |
| Characters | lower-case letters, numbers, or hyphens |
| Start / end | Must begin with a letter; cannot end with a hyphen |
| Uniqueness | Different from any other environment name in the organization; cannot be changed after creation |

### Create environment fields (UI)

| Field | Description |
|-------|-------------|
| Select environment type | Pay-as-you-go only: Base, Intermediate or Comprehensive. Not shown to Subscription customers. |
| Name | Programmatic environment name. |
| Display Name | Name shown in the UI. |
| Description | Optional. |
| Instance | Optional. The Apigee instance that loads, deploys and serves traffic for the environment. |
| Environment group | Optional. Add to an existing environment group. |
| Deployment type | Deploy individual API proxies or an archive of the API proxy configuration; cannot be changed after the environment is created. |

### Editable properties of an existing environment

| Property | Notes |
|----------|-------|
| Display name | UI and API. |
| Description | UI and API. |
| Environment group | Clear the previous checkbox and select the new group. |
| Environment type | Pay-as-you-go only (Base, Intermediate, Comprehensive). |

## Notes

- Applies to Apigee and Apigee hybrid. Each environment must be attached to at least one Apigee instance (a region-specific virtual machine that loads, deploys and serves proxies for the environment) and to an environment group. Environments not assigned to a group have no hostnames pointing to them and are not accessible.
- Pay-as-you-go environments begin incurring charges once attached to an instance, possibly before any API traffic.
- Creation or editing in the UI may take up to five minutes (creation with an instance attachment; edit; delete). Apigee and Apigee hybrid have limits on environments and environment groups per organization and per region (see Limits: Environment and organization).
- Editing with the API: use the Get environments API to read the modifiable properties and the Update environments API to change them. Forward proxying is configured by setting `forwardProxyUri` on the environment. For Apigee hybrid, use the hybrid forward proxying functionality (Configure forward proxying for API proxies in the hybrid documentation) instead.
- Deleting an environment: you must delete all key value maps and key value entries first, otherwise re-creating the environment causes key value map entry operations to hit encryption/decryption discrepancies. If the Apigee API Analytics add-on is enabled, the environment's analytics data is also deleted; export data first if you want to keep it. Try deletion in a disposable project first.
- If the name of an environment was used before and deleted, proxies may not deploy (see ui-deploy-new.md).
- The source has no code blocks beyond the `use.proxy` property fragments shown above; the Console steps are omitted. Its API steps link to the Create / Get / Update / Delete environments APIs.
- Distance: organization, instance and environment-group administration is covered in `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-working-with (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-archive-deployments.md](./manage-archive-deployments.md)
- [load-balancing-across-backend-servers.md](./load-balancing-across-backend-servers.md)
- [ui-deploy-new.md](./ui-deploy-new.md)
