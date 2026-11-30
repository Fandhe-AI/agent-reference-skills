---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-hooks
---

# Flow Hooks

A flow hook attaches a shared flow so that it runs at the same point for every API proxy deployed to a specific environment, giving you separately implemented and deployed pre-processing or post-processing logic. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

A shared flow is the unit attached to a flow hook. Shared flow definition from the shared flows page:

```xml
<SharedFlow name="default">
    <Step>
        <Name>Spike-Arrest</Name>
    </Step>
</SharedFlow>
```

You attach a shared flow to a flow hook using the Apigee UI (Apigee > Management > Environments > environment > Flow hooks tab, choose the shared flow for the hook and click Save) or the Flowhooks API (`https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.environments.flowhooks`).

## Options / Props

### Flow hook locations (at most one shared flow each)

| Flow hook location | Description |
|---|---|
| Pre-proxy | Executes before a proxy endpoint executes (for example, security enforced across all APIs in an environment) |
| Pre-target | Executes before a target endpoint executes (for example, logging before the request reaches the backend, or removing fields from the request) |
| Post-target | Executes after the target response executes, right after the response comes back from the backend (for example, logging or removing sensitive fields from the backend response) |
| Post-proxy | Executes after the proxy endpoint and right before the response is sent to the client (for example, CORS enforcement, logging the response, formatting) |

### Rules

| Rule | Detail |
|---|---|
| Permission | You must be an org admin to attach a shared flow to a flow hook |
| Count | You can attach only one shared flow to each flow hook |
| Reuse | You can attach the same shared flow to multiple flow hooks |
| Faults | If the attached shared flow raises a fault or errors, the message is rejected and the fault is sent back to the caller |
| Analytics | Rejections are logged to analytics in the context of the called proxy; the shared flow can also throw a fault with a custom code and error message |

## Notes

- Attaching a shared flow to a flow hook has a very broad effect: the shared flow executes at that point for every proxy deployed to that environment. Use a disposable environment first.
- Flow hooks are available only to administrators of an Apigee organization.
- The shared flow is available only to proxies and shared flows deployed to an environment from the organization that contains it.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/shared-flows
- Console steps are omitted (the source also shows them).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-hooks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [shared-flows.md](./shared-flows.md)
- [what-are-flows.md](./what-are-flows.md)
