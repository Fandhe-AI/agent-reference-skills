---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/open-api
---

# OpenAPI and MCP tools

An agent can connect to an external API using an OpenAPI tool by providing the OpenAPI schema; the agent calls the API on your behalf. Parameters can be injected from the session context with the `x-ces-session-context` extension field, and several authentication options are supported. MCP tools connect an agent application to an existing Model Context Protocol (MCP) server and have the same authentication options as OpenAPI tools; they are covered at the end of the usage section.

## Signature / Usage

### Example schema

Adapted (not in the official docs): replaced the fixed server `https://api.pet-service-example.com/v1` with the placeholder `https://YOUR_API_HOST/v1`, because the tool sends the session ID (`X-SESSION`) and owner header to that server. The response code `200:` of `GET /pets/{petId}` became `'200':`, as the other operations write it: unquoted, YAML reads `200` as an integer key, and the OpenAPI 3.0.0 Responses Object says "This field MUST be enclosed in quotation marks (for example, “200”) for compatibility between JSON and YAML."

```yaml
openapi: 3.0.0
info:
  title: Simple Pets API
  version: 1.0.0
servers:
  - url: 'https://YOUR_API_HOST/v1'
paths:
  /pets/{petId}:
    get:
      summary: Return a pet by ID.
      operationId: getPet
      parameters:
        - in: path
          name: petId
          required: true
          description: Pet id
          schema:
            type: integer
      responses:
        '200':
          description: OK
  /pets:
    get:
      summary: List all pets
      operationId: listPets
      parameters:
        - name: petName
          in: query
          required: false
          description: Pet name
          schema:
            type: string
        - name: label
          in: query
          description: Pet label
          style: form
          explode: true
          required: false
          schema:
            type: array
            items:
              type: string
        - name: X-OWNER
          in: header
          description: Optional pet owner provided in the HTTP header
          required: false
          schema:
            type: string
        - name: X-SESSION
          in: header
          description: session id
          required: true
          schema:
            type: string
          x-ces-session-context: $context.session_id
      responses:
        '200':
          description: An array of pets
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/Pet'
    post:
      summary: Create a new pet
      operationId: createPet
      requestBody:
        description: Pet to add to the store
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Pet'
      responses:
        '201':
          description: Pet created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Pet'
components:
  schemas:
    Pet:
      type: object
      required:
        - id
        - name
      properties:
        id:
          type: integer
          format: int64
        name:
          type: string
        owner:
          type: string
        label:
          type: array
          items:
            type: string
```

### Injecting session context variables

Use the `x-ces-session-context` extension field within the parameter definition. The value is the path to the variable within the `context` object.

```yaml
      parameters:
        - name: X-SESSION
          in: header
          description: session id
          required: true
          schema:
            type: string
          # This extension injects the session ID
          x-ces-session-context: $context.session_id
```

Not in the official docs: do not store an end user's credential (such as the token for the **Bearer token** option in Notes) in an agent variable. The source's variable page (variable.md in cx-agent-studio-overview-build) says of dynamic variables: "when they are updated, their new values are appended as `state update` events to the conversation history." The official docs do not say that a variable holding a token is excluded from this. If an API needs per-user credentials, use the **OAuth** option in Notes instead; the official docs do not say whether that option authenticates each end user separately, so stop and check this with the API owner before you rely on it.

### Dynamic server URLs

Agent variables (`$context.variables.VARIABLE_NAME`) and built-in session context variables such as `$context.project_id` can replace segments of `servers.url` and `paths` at runtime. **Do not populate URL variables from end-user input or model-generated values**: CX Agent Studio substitutes them into the request URL and attaches the tool's authentication credentials without checking the host against an allowlist. Set them only from trusted configuration or a validated allowlist (SSRF and credential leakage). The official example, which resolves to `https://staging.api.example.com/v1/pets` when `api_host` is `staging.api.example.com` and `api_version` is `v1`:

```yaml
openapi: 3.0.0
info:
  title: Pets API
  version: 1.0.0
servers:
  - url: 'https://$context.variables.api_host/$context.variables.api_version'
paths:
  /pets:
    get:
      summary: List all pets
      operationId: listPets
      responses:
        '200':
          description: OK
```

- Store full hostnames and path segments in variables: dots and hyphens are parsed as part of the variable name, so don't append a suffix after a reference (`$context.variables.env.example.com`); follow it with `/` or `:`.
- Initialize every referenced variable before the tool runs; an unset custom variable stays as the literal token in the URL.
- OpenAPI tools support only one `url` under `servers`.

### Custom CA certificates

HTTPS endpoints are verified against Google's default trust store. For certificates from other CAs (often needed for internal servers behind Service Directory), upload them in **Custom TLS certificate authorities** or set `tlsConfig.caCerts`; uploaded certificates override the default trust store for that tool, and several can be uploaded for rotation. The server certificate needs a SAN matching the API hostname. Each CA certificate must be binary DER (`.der` or `.cer`, 1 MB or smaller); the console checks only the extension, so a renamed PEM file saves but fails at TLS handshake. Convert PEM to DER (`CERT_NAME` is the file name without extension):

```bash
openssl x509 -in CERT_NAME.pem \
    -outform der \
    -out CERT_NAME.der
```

### Secret Manager authentication steps

1. Create your secret if you don't have one already.
2. Grant the Customer Engagement Suite Service Agent the Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`) role on the new secret.
3. Put your credential in a file that only you can read, or have it ready to pass on stdin.
4. Add a new secret version to your secret from that file or stdin: `gcloud secrets versions add SECRET_ID --project=PROJECT_ID --data-file="FILE" --format='value(name)'` (or `--data-file=-` for stdin), where `PROJECT_ID` is the project in which you created the secret in steps 1 and 2. Omit any newline character at the end.
5. Copy the name of the secret version you just added. The name format is `projects/{project_id}/secrets/{secret_id}/versions/{version_id}`. Use this secret version for the tool configuration. Not in the official docs: with `--format='value(name)'`, the command in step 4 prints this name; check that the `projects/...` part of it is that same project (as its project ID or project number; which of the two the API returns is not stated in the Discovery document).

### MCP tools: test the MCP server independently

Use the full URL of the MCP endpoint that your server exposes, for example one ending in `/mcp` such as `https://example.com/mcp` (the source's wording is in Notes). Test the server locally with curl or Postman to confirm it is up and that the required authentication information is understood.

### MCP tools: custom headers

Custom headers are included in HTTP requests to the MCP server (tool list requests as well as tool execution). Header values must be supplied by variables, so define a variable that contains the header value first. Variables from the session context can also be injected into these headers (see the built-in session context variables on the variables page). The MCP tools page configures a header as a header name plus a variable in the console; it does not show the `x-ces-session-context` extension, which belongs to the OpenAPI schema above. Not in the official docs: use custom-header variables only for values that are not secret. The credential stop condition under "Injecting session context variables" (the source's `state update` quote) applies to these variables too, so for a token or an API key use the authentication type of step 5 ("Select an authentication type.") under "MCP tools: create the tool from the console" instead.

### MCP tools: create the tool from the console

1. Click the tool icon on the right side of the agent builder.
2. Select **MCP tool**.
3. Provide a tool name and a tool description.
4. Provide the server address for the MCP server.
5. Select an authentication type.
6. Optionally define custom headers by providing header names and variables that are used as header values.
   Not in the official docs: only for values that are not secret; for a credential, use step 5 (see "MCP tools: custom headers").
7. Click **Create**.

## Notes

- Security: actions performed by the OpenAPI tool run with the permissions granted to the CX Agent Studio service account, not the direct permissions of the end user. If that service account can invoke Cloud Run functions, the tool can potentially call any function accessible by it, even if the end user lacks direct access (transitive access risk).
- Mitigations from the source: (1) deploy agent applications in a dedicated project, separate from other critical resources or sensitive functions; (2) use VPC Service Controls to define a service perimeter around sensitive services; (3) grant the CX Agent Studio service account only the minimum IAM roles and permissions required.
- Not in the official docs: a dedicated project, VPC Service Controls and a least-privilege service account limit what the agent can reach, but they do not tell users of the same agent apart, and a tool input such as `X-OWNER` is not proof of who the caller is; for an API whose permissions differ per user, the backend must authorize each operation and target resource based on a verified user identity.
- Authentication options: service agent ID token, service account auth, OAuth, API key, bearer token.
- Service agent ID token: CX Agent Studio generates an ID token using the Customer Engagement Suite service agent (format `service-{PROJECT_NUMBER}@gcp-sa-ces.iam.gserviceaccount.com`) and adds it to the authorization HTTP header. Not in the official docs: in the same project or across projects, what matters is whether the service agent effectively has `run.routes.invoke` (or `cloudfunctions.functions.invoke` for a 1st gen function) on the target resource; if it does not, grant the invoker role for the target's type on that target only (not on the project): `roles/cloudfunctions.invoker` on a 1st gen function, and `roles/run.invoker` on the target Cloud Run service (for a 2nd gen function, its underlying Cloud Run service). The source says "If Cloud Run functions and Cloud Run services are in the same project as the agent, you don't need additional IAM permissions to call them. If they are in different projects, an ID token can be used to access Cloud Run functions and Cloud Run services after you grant the roles/cloudfunctions.invoker and roles/run.invoker roles to the service agent address"; a target with invoker IAM checks still needs the permission, so the page states the rule by permission; the per-type rule follows the GA `gcloud functions add-invoker-policy-binding` help, which says "For Cloud Functions (1st gen), this adds the Cloud Functions Invoker binding to the IAM policy of the specified function." and "For Cloud Functions (2nd gen), this adds the Cloud Run Invoker binding to the IAM policy of the specified function's underlying Cloud Run service." So use `roles/cloudfunctions.invoker` on a 1st gen function, and `roles/run.invoker` on the Cloud Run service of a 2nd gen function or on a Cloud Run service.
- Service account auth: provide the service account email; the email is used to generate an access token sent in the `Authorization` header. The user configuring the tool needs `roles/iam.serviceAccountUser`; the Customer Engagement Suite service agent needs `roles/iam.serviceAccountTokenCreator`; the service account needs permissions on the service hosting the tool. For cross-project service accounts, ensure your organization policy supports it; both permissions must be granted in the project that contains the service account. Not in the official docs: the source does not say on which resource in that project to grant them. A grant on the project applies to all service accounts in it; the IAM page "Manage access to service accounts" describes access "to a single service account" and says "To manage a principal's access to all service accounts in a project, folder, or organization, manage their access at the project, folder, or organization level". Grant both roles on the tool's dedicated service account only, with `gcloud iam service-accounts add-iam-policy-binding SA_EMAIL --member=... --role=...` (gcloud 593.0.0 help: "Adding a binding to a service account grants the specified member the specified role on the service account."), not on the project. Whether CX Agent Studio accepts these roles on the service account instead of on the project is not stated in the official docs.
- OAuth: provide the OAuth information for the service; for a Google service, configure OAuth for the service first.
- API key: provide the key name, request location (header or query string) and API key (supplied via a Secret Manager secret version). Only global Secret Manager is supported; regional secrets are unsupported. Not in the official docs: prefer the header when the target API accepts it; if the API requires the query string, the key ends up in the request URL, so make sure that URL logging on the target API and on any proxy in between masks or omits it.
- Bearer token (source): "You can configure bearer token authentication to pass a bearer token stored in a session context variable in the `Authorization` header of the OpenAPI tool request. This option is useful when the agent needs to pass a token collected from the end user to another API." Specify the variable as `$context.variables.VARIABLE_NAME`. Not in the official docs: see the credential stop condition under "Injecting session context variables".
- Try new tools against a disposable project first; OpenAPI tools can call create/update operations of the target API.
- Adapted from the official docs: the source schema sets `servers: - url: 'https://api.pet-service-example.com/v1'`; it was replaced with `https://YOUR_API_HOST/v1`. Use your own API server there: the tool sends the `X-SESSION` header (filled from `$context.session_id`) and the optional `X-OWNER` header to it.
- Corrected from the official docs: the source schema writes `200:` (unquoted) under `responses` of `GET /pets/{petId}`, which PyYAML 6.0.2 `safe_load` reads as the integer key `200`; the OpenAPI 3.0.0 Responses Object requires status codes in quotation marks, so the page writes `'200':` like the source's `'200'` and `'201'` keys on the other operations.
- Adapted from the official docs: the source's Secret Manager steps say "Copy your credential into the clipboard." and "Add a new secret version to your secret. Paste your credential as the secret value."; steps 3 and 4 use a protected file or stdin instead, so the credential is not left in clipboard history or clipboard sync. The gcloud 593.0.0 help for `gcloud secrets versions add` says `--data-file=PATH` is the "File path from which to read secret data. Set this to "-" to read the secret data from stdin." `FILE` is in double quotes, so a path that contains spaces stays one argument. `--format='value(name)'` is added so that the command prints the version name: in gcloud 593.0.0, `lib/surface/secrets/versions/add.py` returns the `SecretVersion` from `AddVersion`, and the `secretmanager` v1 Discovery document (revision 20261021) describes `SecretVersion.name` as "The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*`."
- Source: https://secretmanager.googleapis.com/$discovery/rest?version=v1 (Discovery document `secretmanager.v1`, revision 20261021; `SecretVersion.name`)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/add (`--data-file`; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://spec.openapis.org/oas/v3.0.0.html (Responses Object, Patterned Fields; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/iam/docs/manage-access-service-accounts (single service account vs project-level access; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/variable#dynamic (`state update` events, quoted in the credential stop condition; retrieved 2026-11-21; CC BY 4.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/open-api (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- MCP limitation: CX Agent Studio only supports StreamableHttpTransport-based servers; SSE transport servers are not supported.
- MCP servers: build your own with the official MCP SDKs or other reliable third-party SDKs such as FastMCP, then deploy it to a hosting service such as Cloud Run or Compute Engine. Alternatively use a prebuilt server such as a Google Cloud MCP server.
- MCP custom headers: if a header variable does not contain a value and there is no default value at runtime, the header is not included in requests.
- MCP servers hosted on Cloud Run: the recommended authentication option is **Service Agent ID Token**, which uses the CX Agent Studio service account (format `service-{PROJECT_NUMBER}@gcp-sa-ces.iam.gserviceaccount.com`). Grant the Cloud Run Invoker role (`roles/run.invoker`) to that service account so it can send requests with its own identity. The source text says "Cloud Run job" in this paragraph while the surrounding text refers to servers hosted on Cloud Run.
- MCP: test at least one tool before adding additional tools to the agent, to confirm the authentication information is set up correctly.
- MCP tools here are the agent calling an external MCP server; the CX Agent Studio remote MCP server that coding assistants use to edit CX Agent Studio resources is on `mcp-server.md`.
- The MCP tools page has no code example of its own; the session context YAML above is from this OpenAPI page.
- Adapted from the official docs: the MCP tools page says "Servers built using StreamableHttpTransport end with the suffix (`/mcp` or `/mcp/`). For example, if the server is hosted at `https://example.com`, the correct URL to send requests to the server would be `https://example.com/mcp`."; the page tells readers to use the full endpoint URL instead. The MCP specification (2026-07-28, Streamable HTTP) says "The server MUST provide a single HTTP endpoint path (hereafter referred to as the MCP endpoint) that supports POST. For example, this could be a URL like `https://example.com/mcp`.", so `/mcp` is an example path; enter the full URL of the endpoint your server exposes.
- Source: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http (MCP endpoint; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/add-invoker-policy-binding (1st gen and 2nd gen invoker bindings; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/mcp (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [tool.md](./tool.md)
- [python.md](./python.md)
- [mcp-server.md](./mcp-server.md)
