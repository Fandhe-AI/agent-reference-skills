---
source: https://docs.cloud.google.com/endpoints/docs/openapi/restricting-api-access-with-api-keys
---

# Restrict API Access with API Keys

Use API keys to restrict access to specific API methods or all methods of an Endpoints API. The proxy (ESP; ESPv2 also calls Service Control to verify keys) validates the key and its association with a project's enabled API. This page merges the background page "When and why to use API keys".

## Signature / Usage

### Restrict all API methods (OpenAPI 2.0)

Add the `api_key` security scheme under `securityDefinitions:`, then at the top level of the file (not indented or nested) add `api_key: []` to the `security` directive. Don't place anything inside the brackets: the OpenAPI specification requires an empty list for security schemes that don't use OAuth.

```yaml
securityDefinitions:
  # This section configures basic authentication with an API key.
  api_key:
    type: "apiKey"
    name: "key"
    in: "query"
```

```yaml
security:
  - api_key: []
```

### Restrict all API methods (OpenAPI 3.x)

```yaml
components:
  securitySchemes:
    api_key:
      type: "apiKey"
      name: "key"
      in: "query"
```

```yaml
security:
  - api_key: []
```

### Restrict specific API methods

Add an empty security directive at the top level (not indented or nested) to apply it to the entire API, define the `api_key` scheme as above, then add `api_key: []` to the `security` directive in the method's definition.

```yaml
security: []
```

OpenAPI 2.0 method definition:

```text
...
paths:
  "/echo":
    post:
      description: "Echo back a given message."
      operationId: "echo"
      security:
      - api_key: []
      produces:
      ...
```

OpenAPI 3.x method definition:

```text
...
paths:
  /echo:
    post:
      description: "Echo back a given message."
      operationId: "echo"
      security:
      - api_key: []
      requestBody:
      ...
```

### Remove the API key restriction for a method

Add an empty `security` directive in the method's definition (OpenAPI 2.0 shown; OpenAPI 3.x uses `requestBody:` after it):

```text
  ...
  paths:
    "/echo":
      post:
        description: "Echo back a given message."
        operationId: "echo"
        security: []
        produces:
        ...
```

### Call an API using an API key

Supply the key in a query parameter named `key`. `ENDPOINTS_HOST` and `ENDPOINTS_KEY` are environment variables containing your API hostname and API key.

Adapted (not in the official docs): `https://` is added before `${ENDPOINTS_HOST}`.

```bash
curl "https://${ENDPOINTS_HOST}/echo?key=${ENDPOINTS_KEY}"
```

## Options / Props

### Which project should the API key be created in

| Situation | What to do |
|---|---|
| Need to distinguish callers (for example for quotas) and each caller has its own Google Cloud project | Grant each user permission to enable your API (see Controlling who can enable your API); they enable the API in their own project and create their own API key. |
| Need to distinguish callers, but not all callers have Google Cloud projects | Create a separate project and API key for each caller; enable your API in each project; give the key to each caller. Name projects so you can identify the caller. |
| No need to distinguish callers, but need different API key restrictions | Create an API key for each caller in the project the API is configured in, or a project the API is enabled in, with the restrictions you need. |
| No need to distinguish callers or restrictions, but want to require a key (for example to prevent anonymous access) | Create one API key for all callers in the project the API is configured in, or a project the API is enabled in; give the same key to every caller. |

### API keys vs authentication

| | API keys | Authentication tokens |
|---|---|---|
| Identify | The calling project (the application or site) | The user (the person) |
| Provide | Project identification and project authorization (the caller has been granted access and enabled the API in its project) | User authentication and user authorization |
| Security | Generally not considered secure; no expiration unless revoked or regenerated | Secure way of identifying the calling user |

## Notes

- If you set an API key requirement, requests to the protected method, class, or API are rejected unless they have a key generated in your project or within other projects of developers granted access to enable your API. The project the key was created in isn't logged and isn't added to the request header; view the consumer project under Endpoints > Services (filter for a specific consumer project).
- Best practice: if you rely on API keys to protect access to your API and user data, set `--service_control_network_fail_policy` to `close` in the ESPv2 startup options. The default is `open`. ESPv2 calls Service Control to verify API keys; with `close`, if a network failure prevents verification, requests with potentially fraudulent keys are rejected.
- Security: API keys are part of the request and are considered vulnerable to man-in-the-middle attacks and less secure than short-lived tokens or signed requests; use them in addition to an authentication method, and don't use API keys by themselves when API calls contain user data. They are typically accessible to clients, easy to steal, and have no expiration unless the project owner revokes or regenerates the key. API keys cannot be used for identifying individual users, secure authorization, or identifying the creators of a project; Service Infrastructure doesn't provide a method to directly look up projects from API keys.
- When to use API keys: to block anonymous traffic, control the number of calls made to your API, identify usage patterns (application usage appears in APIs & services), or filter logs by API key. Quotas require each request to pass an API key so Endpoints can identify the calling project.
- Application restrictions specify which websites, IP addresses, or apps can use a key. If you use HTTP referrers (websites), include a scheme: `https://example.com/*` is valid, `example.com/*` is not.
- For other `api_key` definition options, see the OpenAPI limitations page (api_key definition limitations).
- The method-definition YAML fragments contain `...` as the source writes them, so they are fenced as `text`. The source also shows the OpenAPI 3.x variant of the "remove restriction" fragment (same, with `requestBody:` after `security: []`).
- Omitted: the decision tree image and the Console steps.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/restricting-api-access-with-api-keys (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/when-why-api-key (retrieved 2026-11-30; CC BY 4.0, merged: API keys vs authentication)
- Distance: API key creation and restrictions (Google Cloud authentication) are covered by `gcp-foundation`.
- Adapted from the official docs: the request that sends the API key uses `https://${ENDPOINTS_HOST}`. `ENDPOINTS_HOST` is the API host name without a scheme, so the URL is written with `https://`; with a bare host name curl uses plain HTTP and the credential would be sent unencrypted.

## Related

- [specify-esp-v2-startup-options.md](./specify-esp-v2-startup-options.md)
- [control-api-access.md](./control-api-access.md)
- [service-account-authentication.md](./service-account-authentication.md)
