---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool
---

# Playbook OpenAPI tool inputs and authentication

OpenAPI tool inputs are derived from the user's conversation with the LLM, using the schema as a guide. Inputs can also come from session parameters or from default values in the schema. Authentication options for calling the external API: Dialogflow CX Service Agent ID token, service account, API key, OAuth client credentials, Bearer token, mutual TLS, custom CA certificate, with Secret Manager for stored credentials. Private network targets are reached through Service Directory.

## Signature / Usage

### Read inputs from session parameters

Specify session parameters to pass as inputs with `x-agent-input-parameter`. If no such session parameters are available, the LLM-generated input is passed to the tool.

```yaml
     parameters:
       - in: query
         name: petId
         required: true
         description: Pet id
         schema:
           type: integer
           x-agent-input-parameter: petId # Reads from the $session.params.petId
       - in: header
         name: X-other
         schema:
           type: string
           x-agent-input-parameter: $request.payload.header # Reads from the header specified in the request payload input
     requestBody:
       required: false
       content:
         application/json:
           schema:
             type: object
             properties:
               name:
                 type: string
                 x-agent-input-parameter: petName # Reads from the $session.params.petName
                 description: Name of the person to greet (optional).
               breed:
                 type: string
                 description: Breed of the pet.
```

### Default values

Default values apply only when an LLM-generated input value or session parameter-based input value isn't available for that parameter or property. If no LLM-generated value, session parameter value or default value is present, the input is unspecified.

Defaults apply only when no LLM-generated value or session parameter value is available; with none of these, the input is unspecified.

```yaml
     parameters:
       - in: query
         name: zipcode
         required: true
         description: Zip code to search for
         schema:
           type: integer
           default: 94043
     requestBody:
       content:
         application/json:
           schema:
             type: object
             properties:
               breed:
                 type: string
                 description: Breed of the pet.
               page_size:
                 type: integer
                 description: Number of pets to return.
                 default: 10
```

### Bearer token from a session parameter

Designate a session parameter as the Bearer token in the tool authentication settings, for example `$session.params.<parameter-name-for-token>`, then assign the token at runtime:

```text
DetectIntentRequest {
  ...
  query_params {
    parameters {
      <parameter-name-for-token>: <the-auth-token>
    }
  }
  ...
}
```

### Private network: Dialogflow CX Service Agent address

The Dialogflow CX Service Agent service account with the following address must exist for your agent project:

```text
service-agent-project-number@gcp-sa-dialogflow.iam.gserviceaccount.com
```

## Notes

### Authentication options

- Dialogflow CX Service Agent: Dialogflow CX generates an ID token with the Dialogflow CX Service Agent and adds it in the authorization HTTP header. The ID token can access Cloud Run functions and Cloud Run services after you grant the Cloud Functions Invoker (`roles/cloudfunctions.invoker`) and Cloud Run Invoker (`roles/run.invoker`) roles to `service-agent-project-number@gcp-sa-dialogflow.iam.gserviceaccount.com`; if they are in the same resource project, no additional IAM permission is needed.
- Service account: authenticates tool requests to any Google APIs that support it; the service account email is used to generate an access token sent in the `Authorization` header. You need Service Account User (`roles/iam.serviceAccountUser`); grant the Dialogflow CX Service Agent Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`); the service account needs permissions to access the service that hosts the tool. Across projects, verify that your organization policy supports it, and grant both permissions in the project that contains the service account.
- API key: provide the key name, request location (header or query string) and API key. Supplying the key through Secret Manager is recommended. After Dec 14, 2026, exported agents don't contain raw value API keys.
- OAuth: the client credentials flow is supported for server-to-server authentication (when the Generative AI App Builder is the resource owner and no end-user authorization is needed). Configure the client ID, client secret and token endpoint from an OAuth provider; Dialogflow CX exchanges an OAuth access token and passes it in the authorization header. Supplying the client secret through Secret Manager is recommended; exported agents don't contain raw value client secrets after Dec 14, 2026.
- Bearer token: passed dynamically from the client through a session parameter and included in the authorization header. For a static token, supplying it through Secret Manager is recommended; after Dec 14, 2026 passes, exported agents don't contain raw value Bearer tokens.
- Mutual TLS: custom client certificates are set at agent level under the **Security** tab in agent settings; the certificate (PEM format) and private key (PEM format) are required, and the client certificate is then used during mutual TLS for all tools and webhooks. Custom CA certificates are described on the Dialogflow CX custom CA page.
- Secret Manager (for OAuth, API key or Bearer token): create the secret, grant the Dialogflow Service Agent the **Secret Manager Secret Accessor** role (`roles/secretmanager.secretAccessor`), add a secret version with the credential as value (omit any newline at the end), copy the secret version name (format `projects/{project_id}/secrets/{secret_id}/versions/{version_id}`) and paste it in the **Secret version** box of the tool's authentication type. Only global Secret Manager is supported; regional secrets are unsupported. Secret Manager itself is covered by gcp-security.
- Stored credentials (release notes, December 2, 2026): `Tools.UpdateTool`, `Tools.CreateToolVersion` and `Tools.RestoreToolVersion` redact stored tool credentials from API responses, and changing the endpoint with `Tools.UpdateTool` requires re-supplying or clearing stored inline credentials instead of keeping `"REDACTED"` values.

### Private network access

- The OpenAPI tool integrates with Service Directory private network access to reach API targets in your VPC network, keeping traffic within the Google Cloud network and enforcing IAM and VPC Service Controls. Service Directory endpoints created by Private Service Connect are not supported.
- Configure your VPC network and Service Directory endpoint, then grant the Dialogflow CX Service Agent `roles/servicedirectory.viewer` on the Service Directory project and `roles/servicedirectory.pscAuthorizedService` on the network project (the source writes `servicedirectory.viewer` and `servicedirectory.pscAuthorizedService`). Provide the Service Directory service with the OpenAPI schema and optional authentication when you create the tool.

### Other notes

- The Bearer token snippet is labeled `json` in the source but is not JSON; it is kept as written in a `text` fence.
- IAM in general and service accounts are covered by gcp-foundation.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool (retrieved 2026-11-28; authentication notes re-checked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 2, 2026; retrieved 2026-12-24)

## Related

- [playbook-tool-openapi.md](./playbook-tool-openapi.md)
- [playbook-tool.md](./playbook-tool.md)
- [playbook-tool-function.md](./playbook-tool-function.md)
