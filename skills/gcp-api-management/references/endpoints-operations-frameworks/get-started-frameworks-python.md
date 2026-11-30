---
source: https://docs.cloud.google.com/endpoints/docs/frameworks/python/get-started-frameworks-python
---

# Getting started with Endpoints Frameworks for Python

Tutorial: configure, deploy and send requests to a sample API using Cloud Endpoints Frameworks for Python, which is integrated with the App Engine standard Python 2.7 runtime. Billable components: Endpoints and App Engine (see their pricing pages).

Runtime status: Python 2.7 (`python27`) on App Engine standard reached end of support on 2024-01-31, is deprecated from 2026-01-31 and is decommissioned on 2027-01-31; the App Engine support schedule says of runtimes past end of support "you can no longer create or update apps on these runtimes", so `gcloud app deploy` of this Python 2.7 sample may not be possible. For a new API on App Engine standard, use ESPv2 for OpenAPI (see [about-cloud-endpoints.md](../endpoints-overview-openapi/about-cloud-endpoints.md)).

## Signature / Usage

### Set up

```bash
gcloud components update
```

Make sure the `app-engine-python` and `app-engine-python-extras` gcloud components are installed (the source's App Engine standard Python setup).

```bash
gcloud auth login
```

```bash
gcloud config set project [YOUR_PROJECT_ID]
```

On Linux, set `ENDPOINTS_GAE_SDK` to `[Path-to-Google-Cloud-SDK]/platform/google_appengine`, where the path is the output of:

```bash
gcloud info --format="value(installation.sdk_root)"
```

```bash
gcloud app regions list
```

```bash
gcloud app create \
--project=[YOUR_PROJECT_ID] \
--region=[YOUR_REGION]
```

### Get the sample and install the library

```bash
git clone https://github.com/GoogleCloudPlatform/python-docs-samples
```

```bash
cd python-docs-samples/appengine/standard/endpoints-frameworks-v2/echo
```

```bash
mkdir lib
```

```bash
pip install --target lib --requirement requirements.txt --ignore-installed
```

### Generate the OpenAPI document and deploy the configuration

```bash
python lib/endpoints/endpointscfg.py get_openapi_spec main.EchoApi --hostname [YOUR_PROJECT_ID].appspot.com
```

```bash
gcloud endpoints services deploy echov1openapi.json
```

```text
Service Configuration [2017-02-13r2] uploaded for service [example-project-12345.appspot.com]
```

### Run locally

```bash
dev_appserver.py ./app.yaml
```

```bash
curl \
    --request POST \
    --header "Content-Type: application/json" \
    --data '{"message":"hello world"}' \
    http://localhost:8080/_ah/api/echo/v1/echo
```

### Deploy the backend and send a request

```bash
gcloud endpoints configs list --service=[YOUR_PROJECT_ID].appspot.com
```

Edit `env_variables` in `app.yaml`:

```yaml
env_variables:
  # The following values are to be replaced by information from the output of
  # 'gcloud endpoints services deploy swagger.json' command.
  ENDPOINTS_SERVICE_NAME: YOUR-PROJECT-ID.appspot.com
  ENDPOINTS_SERVICE_VERSION: 2016-08-01r0
```

```bash
gcloud app deploy
```

```bash
curl \
    --request POST \
    --header "Content-Type: application/json" \
    --data '{"message":"hello world"}' \
    https://[YOUR_PROJECT_ID].appspot.com/_ah/api/echo/v1/echo
```

```text
{
 "message": "hello world"
}
```

## Options / Props

| Requirement | Detail |
|---|---|
| Python | 2.7.x only; Python 3.x isn't supported by Endpoints Frameworks. |
| gcloud components | `app-engine-python` and `app-engine-python-extras`. |
| Build tools | Be able to compile C extensions. Windows: Microsoft Visual C++ 9.0 or greater (Microsoft Visual C++ Compiler for Python 2.7). Others: compiler tools (`build-essential`) or Python development headers (`python-dev`). |
| Services | `servicemanagement.googleapis.com` (Service Management API) and `servicecontrol.googleapis.com` (Service Control API). |
| Local server | `dev_appserver.py` listens on `http://localhost:8080` by default; requests go to `/_ah/api/echo/v1/echo`. |

## Notes

- Do not run Python in a virtual environment: the Frameworks packages must be installed in the `lib` subdirectory of the project. Use the `pip` matching your Python 2.7 (or `python -m pip`); on some Debian / Ubuntu releases add the `--system` flag if `DistutilsOptionError` appears; on macOS you may need `sudo xcodebuild -license`.
- `endpointscfg.py` writes `echov1openapi.json`, named from the name and version in the `@endpoints.api` decorator; the `hostname` argument becomes the Endpoints service name. On deploy to App Engine a DNS record `YOUR_PROJECT_ID.appspot.com` is created. Success message: `OpenAPI spec written to ./echov1openapi.json`.
- `gcloud endpoints services deploy` normally enables the required services; it doesn't when you used a third-party application such as Terraform without them, or the project explicitly disabled them (check with `gcloud services list`; enable with `gcloud services enable servicemanagement.googleapis.com`, `gcloud services enable servicecontrol.googleapis.com` and `gcloud services enable ENDPOINTS_SERVICE_NAME`). You can ignore the warnings about paths not requiring an API key.
- Source inconsistency: the source's prose says the service configuration ID is `2017-02-13-r2`, while its output line and the `app.yaml` example use `2017-02-13r2`. Use the ID shown by `gcloud endpoints configs list`.
- Set `ENDPOINTS_SERVICE_NAME` to your project's `appspot.com` name and `ENDPOINTS_SERVICE_VERSION` to your configuration ID in `app.yaml`. Wait a few minutes after `gcloud app deploy` before sending requests.
- The source also shows the PowerShell `Invoke-WebRequest` requests, the Postman steps, the Console steps for tracking activity, and cleanup by project deletion. Deleting a project deletes everything in it: use a disposable project.
- Runtime status: the published `gcp-run` page for the App Engine standard support schedule (https://docs.cloud.google.com/appengine/docs/standard/lifecycle/support-schedule) lists Python 2.7 (`python27`) as a first-generation runtime with End of support 2024-01-31, Deprecated 2026-01-31 and Decommissioned 2027-01-31, and says of runtimes past end of support: "you can no longer create or update apps on these runtimes".
- Distance line: `gcloud app` and App Engine are covered by the `gcp-run` skill; `gcloud services` by `gcp-foundation`.
- Source: https://docs.cloud.google.com/endpoints/docs/frameworks/python/get-started-frameworks-python (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [about-cloud-endpoints-frameworks.md](./about-cloud-endpoints-frameworks.md)
- [known-issues.md](./known-issues.md)
