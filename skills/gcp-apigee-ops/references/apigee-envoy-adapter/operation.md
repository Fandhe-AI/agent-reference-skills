---
source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/operation
---

# Operating Apigee Adapter for Envoy (adapter v2.0.x)

How to obtain an API key for calls proxied through Apigee Adapter for Envoy, use JWT-based authentication (`apigee-remote-service-cli token`), and configure logging, the policy secret mount point, a network proxy, metrics and analytics, multi-environment (multi-tenant) support, data capture for custom reports and mTLS to the Apigee runtime. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### JWT tokens

JWT verification and authentication is handled by Envoy using its JWT Authentication Filter. Once authenticated, the Envoy `ext-authz` filter sends the request headers and JWT to `apigee-remote-service-envoy`, which matches the JWT's `api_product_list` and `scope` claims against Apigee API products.

Create a token with the CLI (the source uses `KEY` and `SECRET` without defining them; set them to the values for `--id` and `--secret` first. `CLI_HOME` is set in getting-started.md):

The command stores the token in `JWT` instead of printing it, so the token does not appear on the terminal or in logs. The source does not show the command's output; this assumes it prints only the token.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the CLI is called by its path under `${CLI_HOME}`, because it is not on `PATH`, and its output is stored in `JWT` with command substitution instead of being printed.

```bash
JWT="$("${CLI_HOME}/apigee-remote-service-cli" token create -c config.yaml --id "${KEY}" --secret "${SECRET}")"
```

Or with the standard OAuth token endpoint (the `Content-type` header is required). The response is written to a new file that only you can read (its path is in `TOKEN_RESPONSE_FILE`) instead of the terminal; the source does not show the response format. Set `JWT` from the token in that file without printing it, and delete the file when you no longer need it:

Adapted (not in the official docs): the response is written with `-o` to a new mode 600 file created by `mktemp`, whose path is kept in `TOKEN_RESPONSE_FILE`, instead of standard output.

```bash
TOKEN_RESPONSE_FILE="$(mktemp)" && curl https://org-env.apigee.net/remote-token/token -d '{"client_id":"myclientid","client_secret":"myclientsecret","grant_type":"client_credentials"}' -H "Content-type: application/json" -o "${TOKEN_RESPONSE_FILE}"
```

Pass the token to Envoy in the Authorization header. `JWT` holds the token from either command above; do not reuse `TOKEN` from the example pages, which holds a Google OAuth access token:

Adapted (not in the official docs): the bearer token variable is `JWT` instead of `TOKEN`, so a Google access token set earlier is not sent through Envoy to the target, and `-i` is replaced by `-s -o /dev/null -w '%{http_code}\n'`, because httpbin's `/headers` returns the request headers it receives, which can include the `Authorization` header with the token.

```bash
curl -s -o /dev/null -w '%{http_code}\n' localhost:8080/httpbin/headers -H "Authorization:Bearer ${JWT}"
```

If Envoy rejects the token with `Jwks remote fetch has failed`, check that the `remote_jwks` URI in the Envoy configuration is valid and reachable by Envoy and that the certificates were set when you installed the Apigee proxy. A GET on the URI should return valid JSON. The source uses `/remote-service/certs` here, while the hybrid example checks `/remote-token/certs`; call the `remote_jwks` URI from your own Envoy configuration:

```bash
curl https://myorg-eval-test.apigee.net/remote-service/certs
```

Inspect a token:

Adapted (not in the official docs): the CLI is called by its path under `${CLI_HOME}`, because it is not on `PATH`.

```bash
"${CLI_HOME}/apigee-remote-service-cli" -c config.yaml token inspect -f path/to/file
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the CLI is called by its path under `${CLI_HOME}`, because it is not on `PATH`, and the token variable is `JWT` (see above).

```bash
"${CLI_HOME}/apigee-remote-service-cli" -c config.yaml token inspect <<< "${JWT}"
```

### Change the policy secret mount point

The Kubernetes Secret with the credentials the adapter uses to authenticate with the remote service proxy has a configurable volume mount point; the default is `/policy-secret`. `REMOTE_SERVICE_HOME` is set in getting-started.md.

Adapted (not in the official docs): the mount point is the source's "For example" value `/my-mount-point` (the same value as the `mountPath` below) instead of `/new-mount_point_name`, and the missing closing single quote is added (the source's command leaves the quote unbalanced). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${REMOTE_SERVICE_HOME}/apigee-remote-service-envoy" --policy-secret '/my-mount-point'
```

Then change the mount point in `$CLI_HOME/samples/apigee-envoy-adapter.yaml` to the same name:

```yaml
volumeMounts:
  - mountPath: /config
    name: apigee-remote-service-envoy
    readOnly: true
  - mountPath: /opt/apigee/tls
    name: tls-volume
    readOnly: true
  - mountPath: /my-mount-point
    name: policy-secret
    readOnly: true
```

### Network proxy

Set these environment variables in the environment of the `apigee-remote-service-envoy` binary (`NO_PROXY` excludes hosts from the proxy):

```text
HTTP_PROXY=http://[user]:[pass]@[proxy_ip]:[proxy_port]
HTTPS_PROXY=http://[user]:[pass]@[proxy_ip]:[proxy_port]
NO_PROXY=127.0.0.1,localhost
```

These `http://` proxy URLs carry the proxy user name and password unencrypted to the proxy; use them only on a trusted network, and set them from a secret store rather than typing real credentials into shell history.

### Multi-environment (multi-tenant) support

One adapter associated with one Apigee organization can service multiple environments. Set `tenant.env_name` to `"*"` in `config.yaml`:

Adapted (not in the official docs): changed `env_name: "*""` to `env_name: "*"` (the source's extra quote makes the YAML invalid; the surrounding text says to set the value to `"*"`), and `allow_unverified_ssl_cert: true` to `false` so the adapter verifies the TLS certificate of the Apigee runtime.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: apigee-remote-service-envoy
  namespace: apigee
data:
  config.yaml: |
    tenant:
      remote_service_api: https://apitest.mydomain.net/remote-service
      org_name: my-org
      env_name: "*"
      allow_unverified_ssl_cert: false
    analytics:
      collection_interval: 10s
    auth:
      jwt_provider_key: https://apitest.mydomain.net/remote-token/token
```

The source puts `allow_unverified_ssl_cert` directly under `tenant` in this ConfigMap and under `tenant.tls` in the mTLS example below; neither page says which level the adapter reads.

Apply the file with `kubectl apply -f "${CLI_HOME}/config.yaml"`. From `$CLI_HOME` (where `./config.yaml` is), generate the sample Envoy configuration, then add the environment metadata to the `virtual_host` or `routes` section of `envoy-config.yaml`:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${CLI_HOME}/apigee-remote-service-cli" samples create \
  -t envoy-1.16 -c ./config.yaml --out myconfigs
```

```yaml
typed_per_filter_config:
  envoy.filters.http.ext_authz:
    "@type": type.googleapis.com/envoy.extensions.filters.http.ext_authz.v3.ExtAuthzPerRoute
    check_settings:
      context_extensions:
        apigee_environment: test
```

### Capture data for custom reports

Create a Data Collector REST resource, define data capture variables with the Apigee `datacollectors` API, generate `envoy-config.yaml` (same `samples create` command as above) and set values for your custom variables (named `dc.XXXXX`) in the `envoy.filters.http.apigee.datacapture` namespace with an Envoy filter.

Adapted (not in the official docs): removed the extra leading space before `- name:` so the list item lines up with the Lua example and `typed_config` is valid YAML.

```yaml
- name: envoy.filters.http.header_to_metadata
  typed_config:
    "@type": type.googleapis.com/envoy.extensions.filters.http.header_to_metadata.v3.Config
    request_rules:
      - header: "Host"
        on_header_present:
          metadata_namespace: envoy.filters.http.apigee.datacapture
          key: dc.host  # host (without the prefix) also works
          type: STRING
        remove: false
```

```yaml
- name: envoy.filters.http.lua
  typed_config:
    "@type": type.googleapis.com/envoy.extensions.filters.http.lua.v3.Lua
    inline_code: |
      function envoy_on_request(request_handle)
        metadata = request_handle:streamInfo():dynamicMetadata()
        metadata:set("envoy.filters.http.apigee.datacapture", "dc.test", "A test string.")
      end
```

### mTLS between the adapter and the Apigee runtime

Supply client-side TLS certificates in the `tenant` section of the adapter's `config.yaml`. This applies to all supported Apigee platforms.

```yaml
tenant:
  tls:
    ca_file: path/ca.pem
    cert_file: path/cert.pem
    key_file: path/key.pem
    allow_unverified_ssl_cert: false
```

## Options / Props

### API key setup (Apigee UI)

| Step | Settings from the source |
|---|---|
| Developer | Use an existing developer or create one under **Publish > Developers**; any name / email works. |
| API product | **Publish > API Products > +CREATE**: **Name** `httpbin-product`, **Display Name** `httpbin product`, **Access** `Public` (a good choice for the example). |
| Product operation | **+ADD AN OPERATION**, **Source** = **Remote Service**; switch the **Source** toggle to type the name manually; in **Remote Service** enter the target service the adapter proxies to (for testing `httpbin.org`, or `httpbin.default.svc.cluster.local` with Kubernetes); in **Operation** enter `/` as the path. |
| Developer app | **Publish > Apps > + App**: **Name** `httpbin-app`, **Developer** the developer you created; in Credentials **+ Add product** and select `httpbin-product`; **Create**; show the **Key** and copy the Consumer Key: this is the API key. |

### `apigee-remote-service-envoy` logging flags

| Element | Required | Description |
|---|---|---|
| `-l`, `--log-level` | Valid levels: `debug`, `info`, `warn`, `error`. | Adjusts the logging level. Default: `info` |
| `-j`, `--json-log` |   | Emits log output as JSON records. |

### Metrics and analytics

| Item | Detail |
|---|---|
| Prometheus metrics | Endpoint `:5001/metrics`; the port number is configurable (see the Configuration file in the adapter reference). |
| Apigee analytics | Request statistics are sent to Apigee and reported under the associated API product name. |
| Envoy / Istio analytics | Use the Envoy admin interface, stats and cluster stats; for Istio, its observability tasks and telemetry configuration. |

## Notes

- Adapted from the official docs: the source sends the token to httpbin's `/headers` with `-i`, which prints the response; `/headers` returns the request headers it receives, which can include `Authorization: Bearer` with the token. Only the HTTP status is printed here (a successful status when Envoy accepts the token).
- Adapted from the official docs: the source runs `apigee-remote-service-cli token create -c config.yaml --id $KEY --secret $SECRET` and the `curl https://org-env.apigee.net/remote-token/token ...` call, which both write the new token to standard output. The page stores the CLI output in `JWT` with command substitution and writes the `curl` response to the file named by `TOKEN_RESPONSE_FILE`, so the token is not shown on the terminal or kept in logs. `mktemp` creates a new file that only the owner can read and write (mode 600); `umask 077` would not be enough, because it applies only when a file is created and `curl -o` keeps the mode of an existing file. The source shows neither output format.
- Adapted from the official docs: the source runs `apigee-remote-service-cli` by its bare name; it is not on `PATH` after the download in getting-started.md, so the commands call `"${CLI_HOME}/apigee-remote-service-cli"`, as the other commands on this page do.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source inconsistency: the source tells you to open `$CLI_HOME/samples/apigee-envoy-adapter.yaml` but applies `$REMOTE_SERVICE_HOME/samples/apigee-envoy-adapter.yaml`; the commands are kept as written.
- Corrected from the official docs: the source wrote `$REMOTE_SERVICE_HOME/apigee-remote-service-envoy --policy-secret '/new-mount_point_name` (no closing quote) and its "For example" command `--policy-secret '/my-mount-point` (same unbalanced quote); the command uses `/my-mount-point`, the value of the `mountPath` entry, with the quote closed.
- Adapted from the official docs: the source passes `$TOKEN` as the bearer token and to `token inspect`; the example pages set `TOKEN` to a Google OAuth access token, so the commands use `JWT` for the adapter token.
- Source inconsistency: `allow_unverified_ssl_cert` is directly under `tenant` in the source's multi-environment ConfigMap and under `tenant.tls` in its mTLS example.
- Corrected from the official docs: the source wrote `env_name: "*""` in the ConfigMap; it is now `env_name: "*"`.
- Adapted from the official docs: the source's multi-environment ConfigMap sets `allow_unverified_ssl_cert: true`, which disables verification of the TLS certificate presented by the Apigee runtime; it is set to `false` here (the value the source's mTLS example uses, where the key sits under `tenant.tls`). The source does not say how to make the adapter trust a self-signed runtime certificate; its `tenant.tls` example (see "mTLS between the adapter and the Apigee runtime") includes a `ca_file` setting.
- Corrected from the official docs: the source's header-to-metadata example started with `    - name: envoy.filters.http.header_to_metadata` (one space deeper than the Lua example) followed by `     typed_config:`, which is invalid YAML; the extra space was removed.
- All logging of `apigee-remote-service-envoy` is sent to stderr.
- Suspected errors left as written: the token URLs differ across pages (`/remote-service/token` and `/remote-service/certs` in some samples, `/remote-token/token` and `/remote-token/certs` in others).
- Multi-environment mode: if `env_name` in `config.yaml` is set to any value other than `"*"`, the adapter returns an error to Envoy and the request is denied when the adapter's `env_name` is not `"*"` or does not match the passed `apigee_environment` metadata.
- Envoy messages such as "Audiences in Jwt are not allowed" or "Jwt issuer is not configured" come from requirements in your Envoy configuration that you may need to modify.
- By default the `remote-token` API proxy is the identity provider (OAuth 2.0 client credentials grant). To use another identity provider, the source points to the Apigee Community article "Using your own Identity Provider with the Apigee Envoy Adapter".
- The network proxy example embeds credentials in `HTTP_PROXY` / `HTTPS_PROXY` over plain `http://`; the proxy must be reachable from `apigee-remote-service-envoy`.
- Omitted blocks: the `kubectl apply -f $REMOTE_SERVICE_HOME/samples/apigee-envoy-adapter.yaml` step after changing the mount point (see the source inconsistency above).
- The source's step 3 says "Change the mount point name to the new name", so the `mountPath` value is the name passed to `--policy-secret`.
- The source also shows a longer `envoy-config.yaml` example with several routes, each sending traffic to a specific environment (`/test` to `apigee_environment: test`, `/prod` to `apigee_environment: prod`), the Apigee UI click-paths for each step, and the second `samples create` example; the pattern is the one shown above.
- Data capture is similar to the Apigee Data Capture policy; it needs a Data Collector REST resource and the Apigee `organizations.datacollectors` API.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/operation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [getting-started.md](./getting-started.md)
- [example-apigee.md](./example-apigee.md)
- [example-hybrid.md](./example-hybrid.md)
- [troubleshooting.md](./troubleshooting.md)
