---
source: https://docs.cloud.google.com/endpoints/docs/openapi/lifecycle-management
---

# API lifecycle management and project planning

Best practices for versioning and staging an Endpoints API described with the OpenAPI specification, plus naming conventions for the extra Cloud projects you may need besides the production backend. For Endpoints Frameworks, the source points to its Java and Python versioning pages.

## Signature / Usage

### Multiple major versions in one project and backend

ESP can manage multiple major versions concurrently as long as the APIs don't have overlapping paths:

```text
http://echo-api.endpoints.my-project.cloud.goog/v1/echo
http://echo-api.endpoints.my-project.cloud.goog/v2/echo
```

## Options / Props

### Versioning rules

| Change | Action |
|---|---|
| Before the initial deployment | Set `info.version` to a major.minor string such as `1.0`; set `basePath` to `v` plus the major version, such as `/v1` |
| Backwards-compatible change (for example a new method) | Increment the minor version in `info.version` (1.2, 1.3, ...) and redeploy |
| Change that breaks client code | Copy the configuration file; increment the major version in `info.version` (2.0, 3.0, ...) and in `basePath` (/v2, /v3, ...); deploy both configuration files and redeploy the backend that has both versions |
| Backend | Implement all major versions in a single backend: simpler routing (by path), one project and one deployment, lower cost |
| Staging | Stage in a separate Google Cloud project before production |

### Project patterns

| Purpose | Example |
|---|---|
| Versioning the API | `my-api.endpoints.my-project.cloud.goog/v1/echo` |
| Development/test instances (each developer, own project) | `my-api.endpoints.dan-dev-project.cloud.goog/v1/echo` |
| Staging | `my-api.endpoints.my-project-staging.cloud.goog/v1/echo` |
| Private alpha, own project (highest isolation) | `my-api.endpoints.my-project-alpha.cloud.goog/v2alpha/echo` |
| Private alpha, same project as a separate service (restrict access to alpha customers) | `my-api-alpha.endpoints.my-project.cloud.goog/v2alpha/echo` |
| Open alpha (same service and project, changed path) | `my-api.endpoints.my-project.cloud.goog/v2alpha/echo` |

## Notes

- Major and minor numbers correspond to Semantic versioning; incrementing the patch version is not required for a backend bug fix.
- ESP tags each request with the version number before routing it. The graphs and logs in **Endpoints** > **Services** show requests per major version and the aggregate, can be filtered by version, show a labeled history after a minor-version redeploy, and keep data for a removed version over the time range it was active.
- Lifecycle example: version 1 served at `/v1/echo` (traffic shown as `1.0`); version 1.1 adds a method (minor increment) and is tested in staging before production; version 2.0 is a backwards-incompatible change served from `/v2/echo` with a second OpenAPI file, both deployed at once; to disable version 1 once its traffic stops, deploy only the version 2 file and redeploy the backend, then remove the version 1 code (historical data from 1.x is retained).
- Staging: use a separate Google Cloud project so that shared project quotas cannot cause a production outage (an errant `for` loop in staging, for example). Name it clearly, for example the production project name with `-staging` and optionally `-prod` on production projects. Service names must be unique on Google Cloud: keep separate configuration files for staging and production, or change the service name per deployment.
- Planning a different environment may mean changing the API or service name, creating a different project, or changing the served path.
- The source also links a Java multiple-versions sample.
- Corrected from the official docs: the source writes three of the example host names (`my‐project`, `my‐project-staging`, `my‐project-alpha`) with the Unicode hyphen U+2010 instead of the ASCII hyphen-minus; host names allow only the ASCII hyphen, so the page uses `-`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/lifecycle-management (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/planning-cloud-projects (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [versioning-an-api.md](./versioning-an-api.md)
- [configure-endpoints.md](./configure-endpoints.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
