---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies
---

# Understanding APIs and API proxies

An API proxy is the managed facade through which you expose a backend as an API: it decouples the app-facing API from backend services, so backend changes do not interrupt apps. This page also lists the key characteristics of API proxy development (flows, flow variables, conditions, policies, shared flows, the Debug tool, fault handling). Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Show revision-level details of an API proxy

```bash
gcloud apigee apis describe PROXY_NAME --verbose --format=json
```

### How API proxies are built

An API proxy is a bundle of XML configuration files and code (such as JavaScript and Java). Ways to create one:

- The Apigee UI (see "Build a simple API proxy").
- Create XML files plus supporting files that define the proxy and import them into Apigee.
- The Apigee API, with a series of REST requests.
- Local development with Apigee in VS Code, deployed as an archive.

### Key points of API proxy development

- You implement API proxies to create APIs; from the client code's perspective, the proxy is the API.
- You arrange proxy logic using flows: a flow is a sequence of stages (steps) that make up the processing path.
- You access state through flow variables, which are available to XML configuration and to Java, JavaScript, or Python extensions; some exist by default and you can create your own.
- You can execute logic conditionally, based on flow variables (for example the user agent).
- Most logic is packaged as policies, configured with XML and arranged as steps in a flow.
- Shared flows collect reusable logic (for example security) that other proxies call; API proxies can also be chained.
- The Debug tool shows each step executed for a request and the variable values at each step.
- Errors are handled as faults; fault handlers customize the error returned to the client, whether it originates from your code or a policy.

## Options / Props

### Endpoint types in an API proxy configuration

| Name | Description |
|---|---|
| ProxyEndpoint | Defines the way client apps consume your APIs: the URL of the proxy and whether apps use HTTP or HTTPS. Policies attached here usually enforce security, quota checks, access control, and rate limiting. |
| TargetEndpoint | Defines the way the proxy interacts with backend services: forwarding to the right backend, security settings, HTTP or HTTPS, other connection information. Policies attached here ensure responses are formatted for the requesting app. |

### API proxy types

| Type | Description |
|---|---|
| Standard proxies | Include only standard policies; suitable for lightweight API solutions; cannot be included in API products. |
| Extensible proxies | Include at least one extensible policy or flow hook; can include much more functionality than standard proxies. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/structure-api-proxies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/apis (gcloud 593.0.0 help); neither source page contains code.
- Do not confuse the version of an API (the public interface) with the revision of an API proxy (an internal, sequentially numbered configuration). The two numbers are unrelated and the revision number is opaque to consuming apps. Revisions let you revert by deploying a previous revision, and let you keep iterating in a test environment while a lower revision is deployed to production.
- A policy is a module that implements a specific management function (security, rate limiting, transformation, mediation) in the request/response flow.
- The source also describes building apps hosted on the API Services platform (JavaScript and Java) with no backend service.
- Flows, policies, flow variables, and fault handling have their own pages in other categories of this skill.

## Related

- [api-development-lifecycle.md](./api-development-lifecycle.md)
- [what-apigee.md](./what-apigee.md)
- [environments-overview.md](./environments-overview.md)
