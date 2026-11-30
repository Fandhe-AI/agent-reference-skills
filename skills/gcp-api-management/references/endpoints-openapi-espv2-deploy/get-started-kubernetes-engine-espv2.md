---
source: https://docs.cloud.google.com/endpoints/docs/openapi/get-started-kubernetes-engine-espv2
---

# Get started with Cloud Endpoints (OpenAPI) on GKE with ESPv2

Tutorial that configures and deploys a sample REST API (described with an OpenAPI 2.0 or OpenAPI 3.x document) and the Extensible Service Proxy V2 (ESPv2) to a Google Kubernetes Engine (GKE) cluster, then creates an API key and sends requests. It uses prebuilt container images of the sample code and ESPv2 stored in Artifact Registry. Part 1 (all required): project, cluster, tools, sample code, `openapi.yaml`, deploy the configuration, deploy the API and ESPv2, get the external IP, send a request by IP address, track activity. Part 2: configure DNS and send a request by FQDN.

## Signature / Usage

### Install tools and create the cluster

Update the gcloud CLI and Endpoints components, authorize gcloud, set the default project, install `kubectl` and the `gke-gcloud-auth-plugin` that `kubectl` uses to authenticate to GKE, and acquire Application Default Credentials.

```bash
gcloud components update
```

```bash
gcloud auth login
```

```bash
gcloud config set project YOUR_PROJECT_ID
```

```bash
gcloud components install kubectl
```

`kubectl` authenticates to GKE through `gke-gcloud-auth-plugin`. Check that the plugin is installed, and install it if the check fails (for gcloud CLI installs from apt or yum, see the `gcp-gke` skill for the package names):

Adapted (not in the official docs): the plugin check and installation are added from the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl).

```bash
gke-gcloud-auth-plugin --version
```

Adapted (not in the official docs): added from the same GKE page.

```bash
gcloud components install gke-gcloud-auth-plugin
```

```bash
gcloud auth application-default login
```

Then create the cluster. The cluster needs an IP alias to use container native load balancing.

```bash
gcloud container clusters create espv2-demo-cluster \
    --enable-ip-alias \
    --create-subnetwork="" \
    --network=default \
    --zone=us-central1-a
```

Note the cluster name and zone for `kubectl` authentication.

### Get the sample code

The source gives clone steps for Java, Python, Go, PHP, Ruby and NodeJS; the Python one is:

```bash
git clone https://github.com/GoogleCloudPlatform/python-docs-samples
```

```bash
cd python-docs-samples/endpoints/getting-started
```

### Configure Endpoints (`openapi.yaml`)

OpenAPI 2.0 (`host` is the service name; replace `YOUR_PROJECT_ID`, `YOUR_SERVICE_ACCOUNT_EMAIL` and `YOUR_CLIENT_ID`):

```yaml
swagger: "2.0"
info:
  description: "A simple Google Cloud Endpoints API example."
  title: "Endpoints Example"
  version: "1.0.0"

host: "echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog"

consumes:
  - "application/json"
produces:
  - "application/json"

schemes:
# Uncomment the next line if you configure SSL for this API.
# - "https"
  - "http"

paths:
  /echo:
    post:
      description: "Echo back a given message."
      operationId: "echo"
      produces:
        - "application/json"
      responses:
        200:
          description: "Echo"
          schema:
            $ref: "#/definitions/echoMessage"
      parameters:
        -
          description: "Message to echo"
          in: body
          name: message
          required: true
          schema:
            $ref: "#/definitions/echoMessage"
      security:
        - api_key: []
  /auth/info/googlejwt:
    get:
      description: "Returns the requests' authentication information."
      operationId: "auth_info_google_jwt"
      produces:
        - "application/json"
      responses:
        200:
          description: "Authenication info."
          schema:
            $ref: "#/definitions/authInfoResponse"
      security:
        - api_key: []
          google_jwt: []
  /auth/info/googleidtoken:
    get:
      description: "Returns the requests' authentication information."
      operationId: "authInfoGoogleIdToken"
      produces:
        - "application/json"
      responses:
        200:
          description: "Authentication info."
          schema:
            $ref: "#/definitions/authInfoResponse"
      security:
        - api_key: []
          google_id_token: []

definitions:
  echoMessage:
    type: "object"
    properties:
      message:
        type: "string"
  authInfoResponse:
    properties:
      id:
        type: "string"
      email:
        type: "string"

securityDefinitions:
  # This section configures basic authentication with an API key.
  api_key:
    type: "apiKey"
    name: "key"
    in: "query"

  # This section configures authentication using Google API Service Accounts
  # to sign a json web token. This is mostly used for server-to-server
  # communication.
  google_jwt:
    authorizationUrl: ""
    flow: "implicit"
    type: "oauth2"
    # This must match the 'iss' field in the JWT.
    x-google-issuer: "jwt-client.endpoints.sample.google.com"
    # Update this with your service account's email address.
    x-google-jwks_uri: "https://www.googleapis.com/service_accounts/v1/jwk/YOUR_SERVICE_ACCOUNT_EMAIL"
    # This must match the "aud" field in the JWT. You can add multiple
    # audiences to accept JWTs from multiple clients.
    x-google-audiences: "echo.endpoints.sample.google.com"
  # This section configures authentication using Google OAuth2 ID Tokens.
  # ID Tokens can be obtained using OAuth2 clients, and can be used to access
  # your API on behalf of a particular user.

  google_id_token:
    authorizationUrl: ""
    flow: "implicit"
    type: "oauth2"
    x-google-issuer: "https://accounts.google.com"
    x-google-jwks_uri: "https://www.googleapis.com/oauth2/v3/certs"
    # Your OAuth2 client's Client ID must be added here. You can add
    # multiple client IDs to accept tokens from multiple clients.
    x-google-audiences: "YOUR_CLIENT_ID"
```

OpenAPI 3.x (replace the contents of `openapi.yaml`; use `servers.url` for the service name and remove any `host` field):

Adapted (not in the official docs): `google_jwt`'s `audiences` is written as a one-item list instead of the source's single string.

```yaml
openapi: 3.0.4
info:
  description: "A simple Google Cloud Endpoints API example."
  title: "Endpoints Example"
  version: "1.0.0"
servers:
  - url: "http://echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog"
    x-google-endpoint: {}

paths:
  "/echo":
    post:
      description: "Echo back a given message."
      operationId: "echo"
      requestBody:
        description: "Message to echo"
        required: true
        content:
          "application/json":
            schema:
              $ref: "#/components/schemas/echoMessage"
      responses:
        '200':
          description: "Echo"
          content:
            "application/json":
              schema:
                $ref: "#/components/schemas/echoMessage"
      security:
        - api_key: []

  "/auth/info/googlejwt":
    get:
      description: "Returns the requests' authentication information."
      operationId: "auth_info_google_jwt"
      responses:
        '200':
          description: "Authentication info."
          content:
            "application/json":
              schema:
                $ref: "#/components/schemas/authInfoResponse"
      security:
        - api_key: []
          google_jwt: []

  "/auth/info/googleidtoken":
    get:
      description: "Returns the requests' authentication information."
      operationId: "authInfoGoogleIdToken"
      responses:
        '200':
          description: "Authentication info."
          content:
            "application/json":
              schema:
                $ref: "#/components/schemas/authInfoResponse"
      security:
        - api_key: []
          google_id_token: []

components:
  schemas:
    echoMessage:
      type: "object"
      properties:
        message:
          type: "string"
    authInfoResponse:
      properties:
        id:
          type: "string"
        email:
          type: "string"

  securitySchemes:
    api_key:
      type: "apiKey"
      name: "key"
      in: "query"

    google_jwt:
      type: "oauth2"
      flows:
        implicit:
          authorizationUrl: ""
          scopes: {}
      x-google-auth:
        issuer: "jwt-client.endpoints.sample.google.com"
        jwksUri: "https://www.googleapis.com/service_accounts/v1/jwk/YOUR_SERVICE_ACCOUNT_EMAIL"
        audiences:
          - "echo.endpoints.sample.google.com"

    google_id_token:
      type: "oauth2"
      flows:
        implicit:
          authorizationUrl: ""
          scopes: {}
      x-google-auth:
        issuer: "https://accounts.google.com"
        jwksUri: "https://www.googleapis.com/oauth2/v3/certs"
        audiences:
          - "YOUR_CLIENT_ID"
```

### Deploy the Endpoints configuration

```bash
gcloud endpoints services deploy openapi.yaml
```

```text
Service Configuration [2017-02-13r0] uploaded for service [echo-api.endpoints.example-project-12345.cloud.goog]
```

`2017-02-13r0` is the service configuration ID (date stamp plus revision number, incremented for deploys on the same day) and the bracketed name is the Endpoints service. You can ignore the warnings about paths not requiring an API key. If `gcloud services list` does not show the required services, enable them and your Endpoints service:

```bash
gcloud services list
```

```bash
gcloud services enable servicemanagement.googleapis.com
gcloud services enable servicecontrol.googleapis.com
```

```bash
gcloud services enable ENDPOINTS_SERVICE_NAME
```

For OpenAPI `ENDPOINTS_SERVICE_NAME` is the `host` value; for gRPC it is the `name` field of the gRPC Endpoints configuration.

### Check the attached service account's permissions

ESP and ESPv2 run as the attached service account (see Notes). Skip these grants only after checking that the attached service account holds the roles; otherwise add them. ESP and ESPv2 need the Service Controller role on the endpoint service configuration (not on the project):

```bash
gcloud endpoints services add-iam-policy-binding SERVICE_NAME \
  --member serviceAccount:SERVICE_ACCOUNT_NAME@DEPLOY_PROJECT_ID.iam.gserviceaccount.com \
  --role roles/servicemanagement.serviceController
```

They also need the Cloud Trace Agent role on the tracing project (`TRACING_PROJECT_ID`; in ESPv2 set with `--tracing_project_id`, default the deploying project):

```bash
gcloud projects add-iam-policy-binding TRACING_PROJECT_ID \
  --member serviceAccount:SERVICE_ACCOUNT_NAME@DEPLOY_PROJECT_ID.iam.gserviceaccount.com \
  --role roles/cloudtrace.agent
```

`SERVICE_NAME` is the endpoint service name and `SERVICE_ACCOUNT_NAME@DEPLOY_PROJECT_ID.iam.gserviceaccount.com` is the attached service account.

### Deploy the API backend and ESPv2

Get cluster credentials for `kubectl` (replace `NAME` and `ZONE`):

```bash
gcloud container clusters get-credentials NAME --zone ZONE
```

Clone `https://github.com/GoogleCloudPlatform/endpoints-samples`, change to `getting-started/`, edit the Kubernetes file `LANG-deployment.yaml` and replace `SERVICE_NAME` in the ESPv2 startup options. Python form:

```yaml
- name: esp
  image: gcr.io/endpoints-release/endpoints-runtime:2
  args: [
    "--listener_port=8081",
    "--backend=http://127.0.0.1:8080",
    "--service=SERVICE_NAME",
    "--rollout_strategy=managed",
    "--healthz=/healthz",
  ]
  readinessProbe:
    httpGet:
      path: /healthz
      port: 8081
```

Go form (the source's PHP, Ruby and NodeJS forms use the same separate-argument style; Java uses `--backend=127.0.0.1:8080`):

```yaml
- name: esp
  image: gcr.io/endpoints-release/endpoints-runtime:2
  args: [
    "--listener_port", "8081",
    "--backend", "127.0.0.1:8080",
    "--service", "SERVICE_NAME",
    "--rollout_strategy", "managed",
    "--healthz=/healthz",
  ]
  readinessProbe:
    httpGet:
      path: /healthz
      port: 8081
```

`--rollout_strategy=managed` makes ESPv2 use the latest deployed service configuration: within a minute after a new configuration is deployed, ESPv2 detects it and starts using it (recommended over a specific configuration ID). The source recommends `imagePullPolicy: Always` so new pods pull the latest ESPv2, and a rolling restart of all pods when a new ESPv2 is released.

For a large fleet (more than 100 Endpoints in the same project), mount the service config instead of `--rollout_strategy=managed`, because the Service Management API has a default quota that a polling fleet can exceed (causing service config update failures):

Adapted (not in the official docs): added `-f` so that curl fails instead of saving an HTTP error body as `service_config.json`.

```bash
curl -f -o "/tmp/service_config.json" -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://servicemanagement.googleapis.com/v1/services/SERVICE/configs/CONFIG_ID?view=FULL"
```

Adapted (not in the official docs): `--from-file=service_config.json:/tmp/service_config.json` is written `--from-file=service_config.json=/tmp/service_config.json` (`[key=]source`).

```bash
kubectl create configmap service-config-configmap \
  --from-file=service_config.json=/tmp/service_config.json
```

Mount the ConfigMap into the container and point ESPv2 at it:

```yaml
containers:
- args:
  - --listener_port=8081
  - --backend=http://127.0.0.1:8080
  - --service_json_path=/etc/espv2_config/service_config.json
  - --healthz=/healthz
  image: gcr.io/endpoints-release/endpoints-runtime:2
  name: esp
  ports:
  - containerPort: 8081
    protocol: TCP
  volumeMounts:
  - mountPath: /etc/espv2_config
    name: service-config-volume
volumes:
- configMap:
    defaultMode: 420
    name: service-config-configmap
  name: service-config-volume
```

Start the Kubernetes service (the file is `java-`, `python-`, `golang-`, `php-`, `ruby-` or `nodejs-deployment.yaml`):

```bash
kubectl apply -f python-deployment.yaml
```

### Get the external IP and send a request

```bash
kubectl get ingress
```

The requests below send the API key. The source's sample serves only plain HTTP on port 80 (`http://IP_ADDRESS:80/...`), which sends the key unencrypted; this page sends them over HTTPS, so configure SSL for the API first: the source's "Configuring SSL" section points to "Enabling SSL for Endpoints" (https://docs.cloud.google.com/endpoints/docs/openapi/enabling-ssl), and the OpenAPI 2.0 sample's comment says to uncomment its `# - "https"` line under `schemes` if you configure SSL for this API.

Note the `EXTERNAL-IP` value (it can take a few minutes). Create an API key on the Credentials page of the same project (Console), then:

```bash
export ENDPOINTS_KEY=AIza...
```

Adapted (not in the official docs): `http://IP_ADDRESS:80` is changed to `https://IP_ADDRESS` so the API key is not sent unencrypted.

```bash
curl --request POST \
   --header "content-type:application/json" \
   --data '{"message":"hello world"}' \
   "https://IP_ADDRESS/echo?key=${ENDPOINTS_KEY}"
```

The API echoes back the message:

```text
{
  "message": "hello world"
}
```

### Configure DNS and send a request by FQDN

The service name is in the `.endpoints.YOUR_PROJECT_ID.cloud.goog` domain, so a small change to `openapi.yaml` creates a DNS A-record. Add `x-google-endpoints` at the top level (OpenAPI 2.0), replacing `YOUR_PROJECT_ID` and `IP_ADDRESS`:

```yaml
host: "echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog"
x-google-endpoints:
- name: "echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog"
  target: "IP_ADDRESS"
```

OpenAPI 3.x (top-level `servers.url` with `x-google-endpoint.target`):

Adapted (not in the official docs): the `url` keeps the scheme (`https://echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog`).

```yaml
servers:
  - url: "https://echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog"
    x-google-endpoint:
      target: "IP_ADDRESS"
```

Redeploy, then call the FQDN:

```bash
gcloud endpoints services deploy openapi.yaml
```

Adapted (not in the official docs): `http://...:80` is changed to `https://` so the API key is not sent unencrypted.

```bash
curl --request POST \
    --header "content-type:application/json" \
    --data '{"message":"hello world"}' \
    "https://echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog/echo?key=${ENDPOINTS_KEY}"
```

With `target: "192.0.2.1"` the deploy creates an A-record resolving to that IP; propagation can take a few minutes.

## Options / Props

### Required services

| Name | Title |
|------|-------|
| `servicemanagement.googleapis.com` | Service Management API |
| `servicecontrol.googleapis.com` | Service Control API |

`gcloud endpoints services deploy` usually enables them, but does not when a third-party application such as Terraform omits them or when the project explicitly disabled them.

### ESPv2 startup options used

| Flag | Purpose in this tutorial |
|------|--------------------------|
| `--listener_port` | Port ESPv2 listens on (`8081`) |
| `--backend` | Address of the API container (`127.0.0.1:8080`) |
| `--service` | Endpoints service name (`SERVICE_NAME`) |
| `--rollout_strategy=managed` | Use the latest deployed service configuration |
| `--healthz=/healthz` | Health check path used by the readiness probe |
| `--service_json_path` | Path of the mounted service config JSON |

## Notes

- Source: https://docs.cloud.google.com/endpoints/docs/openapi/get-started-kubernetes-engine-espv2 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows the Console steps for the API key, the PowerShell and Postman variants, and the Java / PHP / Ruby / NodeJS / Go clone steps and per-language `kubectl apply` commands.
- Adapted from the official docs: the source's sample uses plain `http://` and port 80 (`schemes: http`, `http://IP_ADDRESS:80/...`), so the API key would be sent unencrypted; the request examples here use `https://` and assume SSL is configured as described in "Enabling SSL for Endpoints" (linked from the source). The OpenAPI 2.0 sample's `# - "https"` line is for when you configure SSL.
- The sample OpenAPI documents require an API key on every operation; the two `/auth/info/*` operations also require a Google JWT or Google ID token with the issuer, `jwks_uri` and audiences shown.
- Source inconsistency: the prose says to use the flag `--service_config_path`, while the example uses `--service_json_path`.
- Adapted from the official docs: the source's download command is `curl -o "/tmp/service_config.json" -H ...` without `-f`; `-f` was added so an HTTP error response is not saved as the service config.
- Source inconsistency: the DNS example in the source later refers to the A-record as `echo-api.endpoints.my-project-id.cloud.goog` while the example config uses `example-project-12345`. A separate source snippet for the OpenAPI 3.x `servers` object has `x-google-endpoint: {}` indented more deeply than `url`, which is not valid YAML; it is left out because the full OpenAPI 3.x document above already shows the `servers` object.
- Permissions: ESP and ESPv2 run as the attached service account (the node service account on GKE, usually the Compute Engine default service account; with Workload Identity, the Google service account bound to the pod's Kubernetes service account). The source says the IAM role steps can be skipped if it is the Compute Engine default service account and the service configuration is in the same project, because that account "should have enough permissions"; skip them only after checking that the attached service account actually holds the roles (a default service account does not necessarily have them), and otherwise grant them with the commands under "Check the attached service account's permissions" (`roles/servicemanagement.serviceController` on the endpoint service configuration, `roles/cloudtrace.agent` on the tracing project).
- The source note: for singular or smaller endpoint fleets use `--rollout_strategy=managed` with `SERVICE_NAME`; for large fleets, mount the service configuration.
- Creating the GKE cluster and the Ingress external IP incur charges; use a disposable project and follow "Deleting an API and API instances" in the source to clean up.
- Distance: GKE (clusters, Ingress, Workload Identity) is covered by `gcp-gke`; the `gcloud services` commands and Service Management / Service Control REST pages by `gcp-foundation`; DNS and Cloud DNS by `gcp-networking`.
- Corrected from the official docs: in the OpenAPI 3.x document, `google_jwt` sets `x-google-auth.audiences` to a single string (`audiences: "echo.endpoints.sample.google.com"`); the OpenAPI 3.x extensions reference types `audiences` as `[string]` (https://docs.cloud.google.com/endpoints/docs/openapi/oasv3-extensions, retrieved 2026-11-30, see `oasv3-extensions.md`), and `google_id_token` in the same document uses a list, so it is written as a one-item list.
- Corrected from the official docs: the `kubectl create configmap` example uses `--from-file=service_config.json:/tmp/service_config.json`. `kubectl create configmap --help` (kubectl v1.33.9) gives the form `[--from-file=[key=]source]`, and with `:` kubectl treats the whole value `service_config.json:/tmp/service_config.json` as one file path and fails to read it, so the key and path are separated with `=`.
- Adapted from the official docs: the source creates the cluster before its "Installing and configuring required software" section (`gcloud auth login`, `gcloud config set project`); this page runs those commands first, so that `gcloud container clusters create` runs authorized and in the intended project.
- Corrected from the official docs: the source says the Application Default Credentials user credentials "are needed to authorize `kubectl`". The GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says that `kubectl` and other clients require `gke-gcloud-auth-plugin` and that the plugin is mandatory for Kubernetes 1.26 and later clients; Application Default Credentials alone do not set it up. The page adds the plugin check and installation (the `gcloud components install COMPONENT-IDS` syntax matches the gcloud 593.0.0 help).
- Corrected from the official docs: the OpenAPI 3.x DNS snippet writes `url: "echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog"` without a scheme, while the source's other OpenAPI 3.x examples write a full URL (`http://echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog` in the sample document, `https://echo-api.endpoints.YOUR_PROJECT_ID.cloud.goog` in the configuration steps); without a scheme the value is not an absolute URL with a host. The page uses `https://` here, matching the HTTPS requests on this page (the full sample document above keeps the source's `http://`); keep the scheme of the `servers` entry in your own `openapi.yaml`.
- Source inconsistency: the source says for the Service Controller role "The IAM role is on the endpoint service configuration, not on the project" and grants it with `gcloud endpoints services add-iam-policy-binding SERVICE_NAME`; the IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists, for Service Controller (`roles/servicemanagement.serviceController`), "Lowest-level resources where you can grant this role: - Project", and the OpenAPI Cloud Run tutorial (https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-run-espv2, retrieved 2026-11-30) grants it with `gcloud projects add-iam-policy-binding`. The page keeps the source's service-level command.

## Related

- [deploy-api-backend.md](./deploy-api-backend.md)
- [set-up-cloud-run-espv2.md](./set-up-cloud-run-espv2.md)
- [enable-api.md](./enable-api.md)
