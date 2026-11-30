---
source: https://docs.cloud.google.com/endpoints/docs/frameworks/about-cloud-endpoints-frameworks
---

# About Cloud Endpoints Frameworks (and Frameworks for Python)

Cloud Endpoints Frameworks is a web framework for the App Engine standard Python 2.7 and Java 8 runtime environments. It provides tools and libraries to generate REST APIs and client libraries. You add metadata (annotations in Java, decorators in Python) that defines the API surface. Endpoints Frameworks has a built-in API gateway for API management instead of using ESP. This page also merges the comparison with the Extensible Service Proxy (ESP) and the Python-specific overview.

The Python 2.7 and Java 8 runtimes are past end of support on App Engine standard (see the runtime status in the Notes); for a new API on App Engine standard, ESPv2 for OpenAPI is also supported (see [about-cloud-endpoints.md](../endpoints-overview-openapi/about-cloud-endpoints.md)).

## Signature / Usage

Python decorators (the `@` lines) define the API surface:

```python
@endpoints.method(
    # This method takes a ResourceContainer defined above.
    ECHO_RESOURCE,
    # This method returns an Echo message.
    EchoResponse,
    path="echo",
    http_method="POST",
    name="echo",
)
def echo(self, request):
    output_message = " ".join([request.message] * request.n)
    return EchoResponse(message=output_message)
```

## Options / Props

### Limitations

| Not supported | Detail |
|---|---|
| Runtimes | Only App Engine standard Python 2.7 and Java 8; no Node.js, PHP or Go runtimes. |
| Python version | Python 2.7.x only; Python 3.x isn't supported. |
| Environments | No App Engine flexible environment, Cloud Run functions, Compute Engine or Google Kubernetes Engine. |

### Endpoints Frameworks vs ESP

| | ESP (Endpoints for OpenAPI / gRPC) | Endpoints Frameworks |
|---|---|---|
| Backend languages | Any language or framework | Python 2.7 or Java 8 with the Frameworks library |
| Where backend runs | OpenAPI: App Engine flexible, GKE, Compute Engine, Kubernetes, on-premises. gRPC: GKE, Compute Engine, Kubernetes, on-premises | App Engine standard only |
| API management | ESP runs in a container alongside each backend instance and calls Service Control | Built-in Endpoints Management module calls Service Control |
| Cost | Priced by calls per month | Free without API management; API management is charged per the Endpoints pricing page |

### Python tooling

| Item | Detail |
|---|---|
| Frameworks library | Installed with pip into the project `lib` directory |
| `endpointscfg.py` | Generates client library bundles, Discovery documents and OpenAPI configuration files (for API management) |

## Notes

- Endpoints Frameworks is the API management built into the App Engine standard Python 2.7 and Java 8 runtimes. It is not the only option for App Engine standard: ESPv2 for OpenAPI supports App Engine standard (generations 1 and 2) by running on Cloud Run as a remote proxy in front of the backend (see [about-cloud-endpoints.md](../endpoints-overview-openapi/about-cloud-endpoints.md) and [architecture-overview.md](../endpoints-overview-openapi/architecture-overview.md)). For a new API, use ESPv2, because the Frameworks runtimes are past end of support (see the runtime status below). On App Engine flexible your services run behind ESP; on Compute Engine, GKE and other environments, behind ESP or ESPv2 (see the platform table in about-cloud-endpoints.md).
- Source inconsistency: the source says "Endpoints Frameworks is the only way to get API management functionality, such as monitoring, logging, and API keys, on the App Engine standard environment." The Endpoints overview (https://docs.cloud.google.com/endpoints/docs/openapi/about-cloud-endpoints, retrieved 2026-11-30) lists "App Engine standard (ESPv2 only)", and the architecture overview (https://docs.cloud.google.com/endpoints/docs/openapi/architecture-overview, retrieved 2026-11-30) says the ESPv2 remote proxy mode "is used to support applications running on serverless platforms such as Cloud Run, Cloud Run functions, and App Engine for standard environments".
- Request path with API management: request to the Endpoints Management module, check request to Service Control, which checks API key / authentication if configured; a rejected request is refused, a permitted one is forwarded to Endpoints Frameworks, which routes it to your backend code. Metrics appear on the **Endpoints Services** page.
- You cannot call a Cloud Endpoints API directly from a push task queue or a cron job.
- Python development process: write the API code (wrap classes and exposed methods, create `Message` classes), create a web server to serve the API, generate the OpenAPI configuration and deploy it, optionally test locally, deploy, generate client libraries, write the client.
- Migrating from Endpoints version 1.0: follow the Python migration guide to move to Endpoints version 2.0 (see the known-issues page for the new App Engine app requirement). Endpoints Frameworks v1 for the App Engine standard environment is shut down (deprecated August 2, 2017, shut down September 3, 2018); see the deprecations table on the known-issues page.
- The source also shows the equivalent Java annotation example (`@ApiMethod(name = "echo")`), which is omitted here.
- Runtime status: the published `gcp-run` page for the App Engine standard support schedule (https://docs.cloud.google.com/appengine/docs/standard/lifecycle/support-schedule) lists Java 8 (`java8`) and Python 2.7 (`python27`) as first-generation runtimes with End of support 2024-01-31, Deprecated 2026-01-31 and Decommissioned 2027-01-31, and says of runtimes past end of support: "you can no longer create or update apps on these runtimes".
- Distance line: App Engine itself is covered by the `gcp-run` skill.
- Source: https://docs.cloud.google.com/endpoints/docs/frameworks/about-cloud-endpoints-frameworks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/frameworks/frameworks-extensible-service-proxy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/frameworks/python/about-cloud-endpoints-frameworks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [get-started-frameworks-python.md](./get-started-frameworks-python.md)
- [known-issues.md](./known-issues.md)
