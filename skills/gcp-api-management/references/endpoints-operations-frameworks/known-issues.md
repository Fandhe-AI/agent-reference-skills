---
source: https://docs.cloud.google.com/endpoints/docs/frameworks/known-issues
---

# Endpoints Frameworks known issues and Endpoints deprecations

Known issues in Cloud Endpoints Frameworks (Java and Python), merged with the Endpoints deprecations page, which lists shut-down Endpoints features.

## Signature / Usage

### Python `requirements.txt` order

Put `google-endpoints` and `google-endpoints-api-management` first to avoid `ImportError: cannot import name locked_file`; add other requirements after these lines:

```text
google-endpoints==4.8.0
google-endpoints-api-management==1.11.1
# Newer versions of rsa module are incompatible with Python 2.7
rsa==4.5; python_version < '3'
```

### Paths with trailing slashes

Endpoints rejects OpenAPI documents with paths that end in a slash, for example:

```yaml
paths:
  "/echo/":
    post:
      description: "Echo back a given message."
```

In Endpoints Frameworks, remove the trailing slash in the Python method decorator or the Java method annotation.

## Options / Props

### Known issues

| Language | Issue | Detail |
|---|---|---|
| Java and Python | Maximum request timeout | For APIs using Endpoints Frameworks version 2, the maximum request timeout is 60 seconds. |
| Java and Python | Migration | Migrating to version 2 requires deploying to a new App Engine app; reusing the old one can route `/_ah/spi` (version 1 path) requests to the version 2 backend, which expects `/_ah/api`. |
| Java and Python | Automatic scaling instances | They don't support background threads, so communication with Google services happens during the request; works with potentially reduced performance. Consider basic or manual scaling. |
| Java | Frameworks 1.0.14 or older | New fields in the Google Service Configuration break parsing (`Failed to parse the HTTP response as service configuration`) for service configurations created after December 5th, 2024; upgrade to 1.0.15 or later (see the Endpoints release notes). |
| Java | Legacy (v1) | Throws an exception when an enum is annotated (old Jackson dependency); migrate to version 2. |
| Python | `ImportError: cannot import name locked_file` | Caused by an `oauth2client` version incompatible with `google-endpoints-api-management`; see the `requirements.txt` order above. |
| Python | `404` when testing locally | All endpoints return `404` under `dev_appserver.py` but work on App Engine; observed with the Django-six library, caused by a `python-future` version conflict (exact Django-six version unknown). |

### Endpoints feature deprecations

The source's table of current Endpoints feature deprecations (columns Feature, Deprecated, Shutdown date, Details) has no rows. Features that were deprecated and have been shut down:

| Feature | Deprecated | Shutdown date |
|---|---|---|
| Cloud Endpoints Frameworks v1 (App Engine standard environment) | August 2, 2017 | September 3, 2018 |
| Cloud Endpoints Portal | March 21, 2022 | March 21, 2023 |

## Notes

- Deprecation policy: "After an Endpoints feature has been officially deprecated, the feature continues to be available for at least the period of time defined in the terms of service. After this period of time, the feature or service is scheduled for shutdown." The deprecation policy applies only to the features or services listed in it.
- Only these features are shut down; Cloud Endpoints for OpenAPI and gRPC with ESP / ESPv2 and Endpoints Frameworks version 2 are not part of these deprecations.
- Details pages: https://docs.cloud.google.com/endpoints/docs/deprecations/frameworks-v1-app-engine-standard and https://docs.cloud.google.com/endpoints/docs/deprecations/endpoints-portal-deprecation.
- The source's Python library fix lists `rsa==4.5` for Python 2.7 only; Endpoints Frameworks supports only Python 2.7.x.
- Runtime status: the published `gcp-run` page for the App Engine standard support schedule (https://docs.cloud.google.com/appengine/docs/standard/lifecycle/support-schedule) lists Python 2.7 (`python27`) as a first-generation runtime with End of support 2024-01-31, Deprecated 2026-01-31 and Decommissioned 2027-01-31, and says of runtimes past end of support: "you can no longer create or update apps on these runtimes".
- Snippet shapes: the paths example is shown by the source as a rejected document, not a recommended one.
- Source: https://docs.cloud.google.com/endpoints/docs/frameworks/known-issues (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/deprecations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [about-cloud-endpoints-frameworks.md](./about-cloud-endpoints-frameworks.md)
- [get-started-frameworks-python.md](./get-started-frameworks-python.md)
