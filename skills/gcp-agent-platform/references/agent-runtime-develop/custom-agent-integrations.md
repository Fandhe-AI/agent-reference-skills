---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent
---

# Custom agent: tracing, environment variables, Secret Manager and credentials

Optional integrations for a custom agent class on Agent Runtime: send traces to Cloud Trace with OpenTelemetry instrumentation in `set_up`, read environment variables, fetch secrets from Secret Manager, and handle ADC, OAuth and external identity provider credentials.

## Signature / Usage

### Send traces to Cloud Trace (OpenInference)

Adapted (not in the official docs): added `"openinference-instrumentation>=0.1.82"`, so an environment that already has openinference-instrumentation 0.1.17 (the minimum that openinference-instrumentation-langchain 0.1.34 accepts) is upgraded to a version in which `hide_inputs=True` also masks the `llm.prompts` attribute. Also added `opentelemetry-exporter-gcp-trace`, the distribution that provides `opentelemetry.exporter.cloud_trace` imported in `set_up` below (see Notes). Put the same packages in the deployment `requirements` so that `set_up` can import them in Agent Runtime.

```bash
pip install openinference-instrumentation-langchain==0.1.34 "openinference-instrumentation>=0.1.82" opentelemetry-exporter-gcp-trace
```

The class below also imports `langchain_google_vertexai` and `langgraph.prebuilt`: install `langchain-google-vertexai` and `langgraph` as well (PyPI distribution names; see Notes). List them and the tracing packages installed above (with the same version specifiers) in the deployment `requirements` (see deploy-an-agent-configuration.md in the agent-runtime-deploy-manage category) so that `set_up` can import them in Agent Runtime.

The exporter writes spans to the project `self.project` as the principal that `google.auth.default()` returns when the agent runs (the identity the agent is deployed with: agent identity, the default service agent or a custom service account; see setup.md). That principal needs Cloud Trace Agent (`roles/cloudtrace.agent`) on `self.project` (not in the official docs); otherwise authentication succeeds but the span export fails. The example (as the source writes it) also sets `self.project` as the quota project with `credentials.with_quota_project(self.project)`, so the principal also needs `serviceusage.services.use` there (Service Usage Consumer, `roles/serviceusage.serviceUsageConsumer`); check that the principal the agent runs as has it on `self.project` as an effective permission, including when it created that project, because roles granted at creation can be removed later (Notes).

`hide_inputs` and `hide_outputs` mask only those attributes (not in the official docs). Other span attributes can still carry sensitive values: openinference-instrumentation-langchain 0.1.34 also writes the LangChain run metadata as JSON to `metadata` and its `session_id`, `conversation_id` or `thread_id` value to `session.id`, records exceptions on the span, and `llm.invocation_parameters` is kept unless `hide_llm_invocation_parameters` is set (the example sets it). If the agent handles sensitive data, export only attributes you allowlist, for example with a span exporter or processor that drops every other attribute before `CloudTraceSpanExporter`, and that also drops or redacts the span events, including `exception` events with their message and stack trace (`exception.message`, `exception.stacktrace`), and the status description: these are stored apart from the attributes (openinference-instrumentation-langchain 0.1.34 `_tracer.py`: `_record_exception` records the error as a span event, and `_update_span` sets `Status(StatusCode.ERROR, run.error)`). The example below does not: it masks only inputs and outputs and sends the run metadata, session IDs and exception events to Cloud Trace as is, so use it as written only where traces may hold that data (the source has no filtering example).

Not in the official docs: `LangChainInstrumentor().instrument()` instruments LangChain for the whole Python process, not only this agent's `self.graph`: openinference-instrumentation-langchain 0.1.34 and 0.1.89 wrap `langchain_core.callbacks.BaseCallbackManager.__init__` (`wrap_function_wrapper("langchain_core.callbacks", "BaseCallbackManager.__init__", ...)`), so every LangChain callback manager created in the process gets the tracer, and the OpenLLMetry `LangchainInstrumentor` (opentelemetry-instrumentation-langchain 0.38.10) wraps the same method. If other agents or other LangChain code run in the same process, their runs, session IDs, metadata and exceptions are also sent to Cloud Trace in `self.project`. Run this agent in a process of its own (one Agent Runtime deployment for this agent only); the dedicated `TracerProvider` below does not separate them, because it only decides where the instrumented spans go. Not in the official docs: the `SimpleSpanProcessor` in this example exports each span as it is recorded; `TraceConfig` masks inputs and outputs, but run metadata (`metadata`), session IDs (`session.id`) and exception events are still exported unredacted (see below and Notes). Use this example only with non-sensitive data, for example in a test project, and limit who can read traces in `self.project` (Cloud Trace User `roles/cloudtrace.user`, "read access to traces", and Cloud Trace Admin `roles/cloudtrace.admin`, "read-write access to traces"; https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtrace).

Adapted (not in the official docs): added `from openinference.instrumentation import TraceConfig` and passed `config=TraceConfig(hide_inputs=True, hide_outputs=True, hide_llm_invocation_parameters=True)` to `LangChainInstrumentor().instrument()`, so the OpenInference input and output span attributes (such as `input.value`, `output.value`, `llm.input_messages`, `llm.output_messages`, `llm.prompts`; full list in Notes) are redacted or dropped, and `llm.invocation_parameters` is dropped, before the spans reach Cloud Trace. Also, `query` returns `dumpd(...)` of the LangGraph state, as in create-a-custom-agent.md, because the state holds LangChain message objects that are not JSON-serializable. Also, the example creates its own `TracerProvider` for the LangChain instrumentation, adds the Cloud Trace processor to it, and passes it with `LangChainInstrumentor().instrument(tracer_provider=...)`, instead of setting the global provider with `trace.set_tracer_provider` and adding the exporter to whatever `trace.get_tracer_provider()` returns, so spans that other instrumentation (such as HTTP or database instrumentation) sends to the global provider are not sent to Cloud Trace; it does not limit the LangChain instrumentation to this agent (see above; Notes).

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str,
        tools: Sequence[Callable],
        project: str,
        location: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project
        self.location = location

    def set_up(self):
        # The additional code required for tracing instrumentation.
        from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import SimpleSpanProcessor
        from openinference.instrumentation.langchain import LangChainInstrumentor
        from openinference.instrumentation import TraceConfig
        import google.cloud.trace_v2 as cloud_trace_v2
        import google.auth

        credentials, _ = google.auth.default()

        tracer_provider = TracerProvider()
        cloud_trace_exporter = CloudTraceSpanExporter(
            project_id=self.project,
            client=cloud_trace_v2.TraceServiceClient(
                credentials=credentials.with_quota_project(self.project),
            ),
        )
        tracer_provider.add_span_processor(
            SimpleSpanProcessor(cloud_trace_exporter)
        )
        LangChainInstrumentor().instrument(
            tracer_provider=tracer_provider,
            config=TraceConfig(
                hide_inputs=True,
                hide_outputs=True,
                hide_llm_invocation_parameters=True,
            )
        )
        # end of additional code required

        import vertexai
        from langchain_google_vertexai import ChatVertexAI
        from langgraph.prebuilt import create_react_agent

        vertexai.init(project=self.project, location=self.location)

        model = ChatVertexAI(model_name=self.model_name)
        self.graph = create_react_agent(model, tools=self.tools)

    def query(self, **kwargs):
        from langchain_core.load import dumpd

        return dumpd(self.graph.invoke(**kwargs))
```

OpenLLMetry alternative package. The OpenInference `TraceConfig` above does not apply to it, and by default it records prompts, completions and tool inputs and outputs in spans. In `.set_up`, before `LangchainInstrumentor().instrument(tracer_provider=tracer_provider)`, add `import os` and `os.environ["TRACELOOP_TRACE_CONTENT"] = "false"` (not in the official docs; see Notes). This does not cover exceptions, which it records on the span regardless of the variable; filter exception events separately, as described above. The same limits apply as for the OpenInference example: use it only with non-sensitive data and limit who can read traces (not in the official docs):

```bash
pip install opentelemetry-instrumentation-langchain==0.38.10
```

### Secret Manager

```bash
pip install google-cloud-secret-manager
```

The class below also imports `langchain_anthropic` and `langgraph.prebuilt`: install `langchain-anthropic` and `langgraph` as well. List them and `google-cloud-secret-manager` (installed above) in the deployment `requirements` (see deploy-an-agent-configuration.md in the agent-runtime-deploy-manage category) so that `set_up` can import them in Agent Runtime.

Adapted (not in the official docs): the secret name is built from `self.project` instead of a fixed `PROJECT_ID`; removed `self.secret_id = secret_id` because `secret_id` is not a parameter of `__init__` (it raises `NameError`) and the secret name is written out in `set_up`. Moved the key from `model_kwargs={"api_key": ...}` to the `api_key=` constructor argument, because langchain-anthropic 1.7.12 reads the client key from the `anthropic_api_key` field (alias `api_key`) and sends `model_kwargs` as request parameters. Also, `query` returns `dumpd(...)` of the LangGraph state, as in create-a-custom-agent.md, because the state holds LangChain message objects that are not JSON-serializable.

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str,
        tools: Sequence[Callable],
        project: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project

    def set_up(self):
        from google.cloud import secretmanager
        from langchain_anthropic import ChatAnthropic
        from langgraph.prebuilt import create_react_agent

        # Get the API Key from Secret Manager here.
        self.secret_manager_client = secretmanager.SecretManagerServiceClient()
        secret_version = self.secret_manager_client.access_secret_version(request={
            "name": f"projects/{self.project}/secrets/SECRET_ID/versions/SECRET_VERSION",
        })
        # Use the API Key from Secret Manager here.
        model = ChatAnthropic(
            model_name=self.model_name,
            api_key=secret_version.payload.data.decode(),  # <- new
        )
        self.graph = create_react_agent(model, tools=self.tools)

    def query(self, **kwargs):
        from langchain_core.load import dumpd

        return dumpd(self.graph.invoke(**kwargs))
```

If you call `set_up()` on an instance to test it locally, do not deploy that instance: its `self.graph` holds the model created with the fetched API key and is pickled with the object. Deploy a new instance on which `set_up()` was never called (see create-a-custom-agent.md; not in the official docs).

### Application default credentials

```python
import google.auth

credentials, project = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
```

The class below imports `langchain_openai` and `langgraph.prebuilt`: install `langchain-openai` and `langgraph` (`google.auth` comes with the Agent Platform SDK). List the same packages in the deployment `requirements` (see deploy-an-agent-configuration.md in the agent-runtime-deploy-manage category) so that `set_up` can import them in Agent Runtime.

Adapted (not in the official docs): removed the default value `= "meta/llama3-405b-instruct-maas"` from `model`, because a parameter with a default cannot precede parameters without defaults (`SyntaxError`), and added `import google.auth.transport.requests`, because `import google.auth` alone does not load the `transport.requests` submodule that `creds.refresh(...)` uses; pass the model name when instantiating. Also, `query` returns `dumpd(...)` of the LangGraph state, as in create-a-custom-agent.md, because the state holds LangChain message objects that are not JSON-serializable.

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str,
        tools: Sequence[Callable],
        location: str,
        project: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project
        self.endpoint = f"https://{location}-aiplatform.googleapis.com"
        self.base_url = f'{self.endpoint}/v1beta1/projects/{project}/locations/{location}/endpoints/openapi'

    def query(self, **kwargs):
        import google.auth
        import google.auth.transport.requests
        from langchain_openai import ChatOpenAI
        from langgraph.prebuilt import create_react_agent

        # Note: the credential lives for 1 hour by default.
        # After expiration, it must be refreshed.
        creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
        creds.refresh(google.auth.transport.requests.Request())

        model = ChatOpenAI(
            model=self.model_name,
            base_url=self.base_url,
            api_key=creds.token,  # Use the token from the credentials here.
        )
        graph = create_react_agent(model, tools=self.tools)
        from langchain_core.load import dumpd

        return dumpd(graph.invoke(**kwargs))
```

### OAuth

Adapted (not in the official docs): added `import google.oauth2.credentials`, because the source uses `google.oauth2.credentials.Credentials` without importing it, and `expiry=EXPIRY`, so that the credentials are refreshed before a request once the token expires; the `# Optional` comments now add "needed for refresh".

```python
import google.oauth2.credentials

credentials = google.oauth2.credentials.Credentials(
    token="ACCESS_TOKEN",
    refresh_token="REFRESH_TOKEN",  # Optional; needed for refresh
    token_uri="TOKEN_URI",          # E.g. "https://oauth2.googleapis.com/token"
    client_id="CLIENT_ID",          # Optional; needed for refresh
    client_secret="CLIENT_SECRET",  # Optional; needed for refresh
    expiry=EXPIRY,
)
```

Set `EXPIRY` to the time the access token expires, as a naive UTC `datetime` (the issue time plus the token response's `expires_in` seconds). In google-auth 2.62.0, "Credentials with :attr:`expiry` set to None is considered to never expire." (`google/auth/credentials.py`, `expired`), so without it the credentials are never refreshed before a request, and `_helpers.utcnow()`, which `expired` compares against, is "offset-native (no timezone info)".

Automatic refresh needs all four of `refresh_token`, `token_uri`, `client_id` and `client_secret` (not in the official docs). With only the access token, the credentials stop working before `expiry`: google-auth refreshes them early, once `expired` is true, which it computes as `_helpers.utcnow() >= self.expiry - _helpers.REFRESH_THRESHOLD` with `REFRESH_THRESHOLD = datetime.timedelta(minutes=3, seconds=45)` (google-auth 2.62.0 bundled with gcloud 593.0.0 and 2.63.0 on PyPI, `google/auth/_helpers.py` and `google/auth/credentials.py`; `before_request` calls `_blocking_refresh`, which refreshes `if not self.valid`). From 3 minutes 45 seconds before `expiry`, the refresh before the next request raises `RefreshError`, even though the server would still accept the token, because without a `refresh_handler`, `Credentials.refresh` raises it with "The credentials do not contain the necessary fields need to refresh the access token. You must specify refresh_token, token_uri, client_id, and client_secret." (google-auth 2.62.0 as bundled with gcloud 593.0.0, `google/oauth2/credentials.py`, `_perform_refresh_token`). So either pass all four fields so the credentials can refresh themselves, or replace the credentials with a new access token before that point (not in the official docs).

## Notes

- Credential types:
  - Application default credentials (ADC) (Service accounts): `google.auth.default(scopes=[...])`; the token lives for 1 hour by default and must be refreshed.
  - OAuth (User accounts): `google.oauth2.credentials.Credentials` from an access token, or `google_auth_oauthlib.flow` for the OAuth 2.0 Authorization Grant Flow (example omitted, see below); `TOKEN_URI`, `CLIENT_ID`, `CLIENT_SECRET` come from the OAuth client credential.
  - Identity providers (External accounts (workload identity federation)): Identity Platform, Firebase Authentication or any OIDC provider. The source lists this item as "credentials from external accounts (workload identity federation)", but its section names Identity Platform and Firebase Authentication for authenticating users ("email/password, phone number, social providers ...") and links google-auth's "Accessing resources from an OIDC identity provider". Not in the official docs: these are two purposes. An ID token from authenticating your app's users is not an IAM credential for calling Google Cloud APIs. For workload identity federation, configure the external identity provider as a provider in a workload identity pool (issuer, attribute mapping and an optional attribute condition), and exchange its credential for short-lived Google Cloud credentials: grant the federated identity direct access to resources, or let it impersonate a service account (Workload Identity User); either way the IAM permissions decide what the agent can call. That page also says to enable the IAM, Security Token Service and Service Account Credentials APIs (https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-other-providers).
- Roles:
  - `roles/secretmanager.secretAccessor`: The source says to grant it to "the agent's service account" (through the Google Cloud console). `SecretManagerServiceClient()` uses the runtime's ADC, so grant it, on each secret the agent reads, to the principal the agent actually runs as (not in the official docs): its agent identity (`principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID`), the default service agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`) or the custom service account.
  - `roles/cloudtrace.agent` (Cloud Trace Agent; not in the official docs for this page): Grant to the principal the agent runs as, on the project the exporter writes to (`self.project`), for the Cloud Trace example. The IAM roles-permissions page for `cloudtrace` (https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtrace) describes it as "For service accounts. Provides ability to write traces by sending the data to Stackdriver Trace" and lists the permissions `cloudtrace.traces.patch` and `telemetry.traces.write`.
- Tracing: import and initialize OpenTelemetry instrumentation in `.set_up`. The OpenLLMetry variant installs `opentelemetry-instrumentation-langchain==0.38.10` and replaces the two OpenInference import lines (`LangChainInstrumentor` and `TraceConfig`) with `import os`, `os.environ["TRACELOOP_TRACE_CONTENT"] = "false"` and `from opentelemetry.instrumentation.langchain import LangchainInstrumentor`, and the `LangChainInstrumentor().instrument(tracer_provider=tracer_provider, config=TraceConfig(...))` call with `LangchainInstrumentor().instrument(tracer_provider=tracer_provider)` (opentelemetry-instrumentation-langchain 0.38.10 `_instrument` reads `kwargs.get("tracer_provider")`); the rest of the class is unchanged. Adapted from the official docs: the source's OpenLLMetry template does not set the variable. `TraceConfig` belongs to OpenInference and does not apply to it: in opentelemetry-instrumentation-langchain 0.38.10, `should_send_prompts()` (`opentelemetry/instrumentation/langchain/utils.py`) reads `os.getenv("TRACELOOP_TRACE_CONTENT") or "true"`, and the package README says "To disable logging, set the `TRACELOOP_TRACE_CONTENT` environment variable to `false`." The callback handler calls `should_send_prompts()` when each chain, LLM and tool span records its input or output, not when the instrumentor is created; `_handle_error` calls `span.record_exception(error)` without that check. Source mentions OpenTelemetry Google Cloud Integration combined with OpenInference or OpenLLMetry.
- Environment variables: make them available through `os.environ` during development and define them at deployment time (see the deploy guide, "Define environment variables").
- Secret Manager: the source's template carries `self.secret_id = secret_id`, which is undefined; replaced in the Adapted block above.
- The source's `google_auth_oauthlib.flow` (`InstalledAppFlow.from_client_config`) example is omitted: as written it reads `flow.credentials` without a token exchange (google-auth-oauthlib 1.5.0, `google_auth_oauthlib/flow.py`: ":meth:`fetch_token` must be called before accessing this") and does not verify the `state` returned to the callback. Follow the OAuth 2.0 web server flow at https://developers.google.com/identity/protocols/oauth2/web-server (verify `state` before exchanging the code), and keep the client config in Secret Manager as the source shows.
- The OAuth block uses uppercase placeholders (`ACCESS_TOKEN`, `REFRESH_TOKEN`, `CLIENT_SECRET`); never hardcode real tokens or client secrets, keep them in Secret Manager.
- Adapted from the official docs: the OpenInference template called `LangChainInstrumentor().instrument()` with no trace configuration, so span attributes carry the conversation and tool payloads to Cloud Trace. `TraceConfig` and its fields `hide_inputs` ("Hides input value & messages") and `hide_outputs` ("Hides output value & messages") are defined in `openinference/instrumentation/config.py` of openinference-instrumentation 0.1.17 (the minimum that openinference-instrumentation-langchain 0.1.34 requires, `openinference-instrumentation>=0.1.17`) and 0.1.82 (latest, which also hides input images and documents); openinference-instrumentation-langchain 0.1.34 and 0.1.89 read `kwargs.get("config")` in `LangChainInstrumentor._instrument` and pass it to `OITracer`. Without code changes, the same fields read the environment variables `OPENINFERENCE_HIDE_INPUTS` and `OPENINFERENCE_HIDE_OUTPUTS`. In 0.1.17, `hide_inputs` does not mask the `llm.prompts` attribute; 0.1.82 does (`(self.hide_inputs or self.hide_prompts) and SpanAttributes.LLM_PROMPTS in key`), so use openinference-instrumentation 0.1.82 or later. Prompts and tool payloads can contain credentials or personal data; restrict who can read Cloud Trace in the project.
- Corrected from the official docs: the ADC template had `model: str = "meta/llama3-405b-instruct-maas",` before non-default parameters and `import google.auth` without `import google.auth.transport.requests`; the Secret Manager template had `self.secret_id = secret_id # <- new`; the OAuth access-token snippet used `google.oauth2.credentials` without an import; the Secret Manager template passed `model_kwargs={"api_key": secret_version.payload.data.decode()},  # <- new`, and in langchain-anthropic 1.7.12 (`langchain_anthropic/chat_models.py`) the client key is `anthropic_api_key: SecretStr = Field(default=SecretStr(""), alias="api_key")` while `model_kwargs` is merged into the request payload (`**self.model_kwargs`).
- Attributes that `TraceConfig(hide_inputs=True, hide_outputs=True)` masks in openinference-instrumentation 0.1.82 (`TraceConfig.mask` in `openinference/instrumentation/config.py`, applied in `_spans.py` when an attribute is set; attribute names from openinference-semantic-conventions 0.1.46): replaced with `__REDACTED__`: `input.value`, `output.value`, `llm.prompts`, `llm.choices`, retrieval document contents, the reranker query; dropped: every `llm.input_messages.*` and `llm.output_messages.*` attribute, `input.mime_type`, `output.mime_type`, `llm.tools`, `input.documents`, `output.documents`, reranker input / output documents, input and output images. The field docstrings are "Hides input value, input images, input documents & messages" and "Hides output value, output images, output documents & messages". Not masked by these two fields: `metadata` (openinference-instrumentation-langchain 0.1.34 `_tracer.py` yields `METADATA, safe_json_dumps(metadata)`), `session.id`, `llm.invocation_parameters` (only with `hide_llm_invocation_parameters`), span names and exception events (`span.record_exception`).
- Corrected from the official docs: the install command was `pip install openinference-instrumentation-langchain==0.1.34` only; its dependency `openinference-instrumentation>=0.1.17` (METADATA `Requires-Dist`, no upper bound) allows 0.1.17, in which `hide_inputs` does not mask `llm.prompts` (see the TraceConfig note above).
- Corrected from the official docs: the same install command did not install the Cloud Trace exporter that `set_up` imports (`from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter`). The PyPI distribution `opentelemetry-exporter-gcp-trace` (1.15.0 checked 2026-11-21) contains `opentelemetry/exporter/cloud_trace/__init__.py` with `class CloudTraceSpanExporter` and requires `google-cloud-trace~=1.1` (module `google.cloud.trace_v2`, also imported in `set_up`), `opentelemetry-api~=1.30` and `opentelemetry-sdk~=1.30` (modules `opentelemetry.trace` and `opentelemetry.sdk.trace`). Neither the `agent_engines` extra of google-cloud-aiplatform 2.10.0 nor the `agent-engines` extra of google-cloud-agentplatform 2.10.0 lists it. The remaining imports of the template are `google.auth` (google-auth, a dependency of both SDKs), `vertexai` (google-cloud-aiplatform), `langgraph.prebuilt` (`langgraph`, pulled in by the `langchain` extra of google-cloud-aiplatform 2.10.0) and `langchain_google_vertexai`, whose package `langchain-google-vertexai` is in none of those extras (the deploy guide lists it among the packages to pin); install it too.
- Packages for the framework imports (wheels checked on PyPI 2026-11-21): `langchain_google_vertexai` is in `langchain-google-vertexai` (3.3.0; its `__init__.py` exports `ChatVertexAI` and marks it `# Deprecated` in `__all__`), `langchain_anthropic` in `langchain-anthropic` (1.7.12), `langchain_openai` in `langchain-openai` (1.8.5), and `langgraph.prebuilt` in `langgraph-prebuilt`, which `langgraph` 1.2.24 requires (`langgraph-prebuilt<1.2.0,>=1.1.3`). `google.cloud.secretmanager` is in `google-cloud-secret-manager` (2.32.0) and `google.cloud.trace_v2` in `google-cloud-trace` (1.21.0). Of these, only `langgraph` is pulled in by an SDK extra (the `langchain` extra of google-cloud-aiplatform 2.10.0); the official page installs none of the framework packages.
- Quota project permission: the Service Usage Consumer role "contains the `serviceusage.services.use` permission, which is required to set a project as the quota project, or use that quota project in a request" (https://docs.cloud.google.com/docs/quotas/set-quota-project; role contents from https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage). Not in the official docs: check the effective permission of the principal the agent runs as, not only the roles it was given when the project was created; for a service account, `gcloud policy-intelligence troubleshoot-policy iam //cloudresourcemanager.googleapis.com/projects/PROJECT_ID --principal-email=EMAIL --permission=serviceusage.services.use` (gcloud 593.0.0; `--principal-email` supports "Only Google Accounts and service accounts"), and for agent identity, confirm that a span export succeeds.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `# Optional` comments on `refresh_token`, `client_id` and `client_secret` now say "needed for refresh", since refresh fails without all four refresh fields.
- Adapted from the official docs: the Secret Manager example used `"projects/PROJECT_ID/secrets/SECRET_ID/versions/SECRET_VERSION"` although `__init__` stores `self.project`; the name is now an f-string with `self.project`.
- Adapted from the official docs: the OAuth example had no `expiry`; `expiry=EXPIRY` was added (google-auth 2.62.0 `google/oauth2/credentials.py` takes `expiry=None` in `Credentials.__init__`).
- Scope (not in the official docs): the tracing example masks inputs and outputs and drops `llm.invocation_parameters` only; run metadata (`metadata`), `session.id` and exception events still reach Cloud Trace, and neither the source nor the SDKs give an allowlist exporter, so this reference does not add one. In openinference-instrumentation 0.1.82 `TraceConfig.mask` returns `None` (the attribute is not set) for `llm.invocation_parameters` when `hide_llm_invocation_parameters` is true (`openinference/instrumentation/config.py`).
- Adapted from the official docs: the OpenInference, Secret Manager and ADC examples returned `self.graph.invoke(**kwargs)` / `graph.invoke(**kwargs)` unconverted; they use `dumpd` from `langchain_core.load` (langchain-core 1.0.0 and 1.8.4).

- Adapted from the official docs: the source calls `trace.set_tracer_provider(TracerProvider())` and then `trace.get_tracer_provider().add_span_processor(...)`. In opentelemetry-api 1.45.2 (`opentelemetry/trace/__init__.py`), `set_tracer_provider` "can only be done once, a warning will be logged if any further attempt is made" (`logger.warning("Overriding of current TracerProvider is not allowed")`), so if the host already set a provider, the exporter would be added to that shared provider and receive the spans of its other instrumentation, which `TraceConfig` does not mask. The example uses its own `TracerProvider` (opentelemetry-sdk 1.45.2 `opentelemetry.sdk.trace.TracerProvider`, which defines `add_span_processor`) and does not set the global one. That keeps other instrumentation's spans out of this exporter, but not other LangChain code in the same process, because the instrumentor wraps `langchain_core.callbacks.BaseCallbackManager.__init__` for the whole process. `BaseInstrumentor.instrument(**kwargs)` passes its keyword arguments to `_instrument` (opentelemetry-instrumentation 0.66b2 `opentelemetry/instrumentation/instrumentor.py`), and `LangChainInstrumentor._instrument` uses `kwargs.get("tracer_provider")` before falling back to `trace_api.get_tracer_provider()` (openinference-instrumentation-langchain 0.1.34 and 0.1.89). opentelemetry-exporter-gcp-trace 1.15.0 requires `opentelemetry-api~=1.30` and `opentelemetry-sdk~=1.30`.
- Exported data (not in the official docs): both tracing variants export through `SimpleSpanProcessor` without filtering attributes or events, so run metadata, session IDs and exception events reach Cloud Trace even with `TraceConfig(hide_inputs=True, hide_outputs=True)` or `TRACELOOP_TRACE_CONTENT=false`. This reference adds no filtering processor; use the examples only with non-sensitive data (for example in a test project), and grant trace read access (`roles/cloudtrace.user`, `roles/cloudtrace.admin`) in `self.project` only to people who may see that data.
## Related

- [create-a-custom-agent.md](./create-a-custom-agent.md)
- [setup.md](./setup.md)
