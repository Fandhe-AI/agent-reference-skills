---
source: https://opencode.ai/docs/providers/#bedrock
---

# Provider: Amazon Bedrock and Google Vertex

Amazon Bedrock uses the AWS default credential chain; Google Vertex uses Application Default Credentials (ADC).

## Signature / Usage

### Bedrock

Amazon Bedrock uses the AWS default credential chain. A named AWS profile is the simplest durable setup; OpenCode also recognizes access-key environments, web identity, and container credentials.

```bash
aws configure sso --profile work
aws sso login --profile work
```

Select the profile and region in provider settings. A configured `profile`, `AWS_PROFILE`, `AWS_ACCESS_KEY_ID`, web identity token file, or container credential URI activates the provider; a region alone does not.

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "amazon-bedrock": {
      "settings": {
        "profile": "work",
        "region": "us-west-2",
      },
    },
  },
}
```

Without an explicit region, OpenCode uses `AWS_REGION`, then `AWS_DEFAULT_REGION`, then `us-east-1`. For a private or VPC endpoint, set `baseURL` while keeping the same profile and region.

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "amazon-bedrock": {
      "settings": {
        "profile": "work",
        "region": "us-west-2",
        "baseURL": "https://bedrock-runtime.vpce.example.com",
      },
    },
  },
}
```

Bedrock API keys use `AWS_BEARER_TOKEN_BEDROCK`. Other AWS variables feed SigV4 and are not stored as OpenCode API-key accounts.

### Vertex

Google Vertex uses Application Default Credentials (ADC) and needs a project before its models become available. Create local ADC, then set the project and location in provider settings.

```bash
gcloud auth application-default login
```

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "google-vertex": {
      "settings": {
        "project": "my-project",
        "location": "us-central1",
      },
    },
  },
}
```

OpenCode also resolves the project from `GOOGLE_VERTEX_PROJECT`, `GOOGLE_CLOUD_PROJECT`, `GCP_PROJECT`, or `GCLOUD_PROJECT`, in that order. It resolves the location from `GOOGLE_VERTEX_LOCATION`, `GOOGLE_CLOUD_LOCATION`, or `VERTEX_LOCATION`, and defaults to `global`, which serves the most models.

```bash
GOOGLE_CLOUD_PROJECT=my-project GOOGLE_VERTEX_LOCATION=europe-west4 opencode --standalone
```

Service accounts work through the same ADC path. Point `GOOGLE_APPLICATION_CREDENTIALS` at the service-account JSON file and still provide a project through settings or one of the project variables above.

```bash
GOOGLE_APPLICATION_CREDENTIALS=/secure/vertex.json \
GOOGLE_CLOUD_PROJECT=my-project \
opencode --standalone
```

Use the single `google-vertex` provider ID for Gemini, Anthropic, and OpenAI-compatible Vertex catalog models. The old `google-vertex-anthropic` provider ID is unavailable in V2.

#### Vertex for organizations

To set Vertex up for everyone, deliver the project and location in managed config (see [Deploy](https://opencode.ai/docs/enterprise/#deploy)).
Each person then creates ADC with `gcloud auth application-default login`.

```jsonc title="/etc/opencode/opencode.json"
{
  "providers": {
    "google-vertex": { "settings": { "project": "acme-ai", "location": "global" } },
  },
}
```

Give people **Vertex AI User** (`roles/aiplatform.user`) on the project.

With Workforce Identity Federation, people sign in to Google Cloud with your identity provider, such as Okta or Entra
ID, through `gcloud`. Deliver the login configuration with MDM, then each person runs:

```bash
gcloud iam workforce-pools create-login-config \
  locations/global/workforcePools/<pool>/providers/<provider> --output-file=login.json
gcloud auth application-default login --login-config=login.json
```

#### Vertex with an identity

Optional. Name an [identity](https://opencode.ai/docs/enterprise/#company-sign-in) on `google-vertex`, and requests send its token instead of
ADC, for example so people sign in without installing `gcloud`. Vertex takes Google OAuth access tokens, so a Google
identity uses `token: "access"`.

```jsonc title="/etc/opencode/opencode.json"
{
  "identities": {
    "google": {
      "type": "oidc",
      "name": "Acme Google",
      "issuer": "https://accounts.google.com",
      "client_id": "<client-id>.apps.googleusercontent.com",
      "client_secret": "<client-secret>",
      "scope": "openid email https://www.googleapis.com/auth/cloud-platform",
      "token": "access",
    },
  },
  "providers": {
    "google-vertex": { "identity": "google", "settings": { "project": "acme-ai", "location": "global" } },
  },
}
```

In the Google Cloud console:

1. Under **Google Auth Platform**, set the audience to **Internal**, so only your organization signs in and Google
   doesn't review the app. This needs Google Workspace or Cloud Identity.
2. Create a client of type **Desktop app**. Google requires its client secret even though it isn't secret in a desktop
   app.

People still need the Vertex AI User role. OpenCode asks Google for a refresh token, so people sign in again only when
Google asks them to. A `gcloud` sign-in works as a `command` identity too:

```jsonc
{
  "identities": {
    "gcloud": { "type": "command", "name": "Google Cloud", "command": ["gcloud", "auth", "print-access-token"] },
  },
}
```

- Tested: OpenCode's tests check that the identity's token reaches Gemini and Claude on Vertex instead of ADC, and that
  `{identity:<id>}` in an `Authorization` header does too.
- Not tested yet: the OAuth client, the `gcloud` commands, and Workforce Identity Federation above against Google
  Cloud itself.

## Notes

- Source: https://opencode.ai/docs/providers/#bedrock and https://opencode.ai/docs/providers/#vertex (tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- Changed since v2.5.1: the default Vertex location is `global` (v2.5.1 documented `us-central1`).
- Keep service-account JSON files outside the repository; do not commit credentials.
- Vertex does not appear until a project resolves; ADC alone does not activate the provider. Bedrock does not appear without a profile or another supported credential-chain input.

## Related

- [Providers](./providers.md)
- [Provider errors](./provider-errors.md)
- [Provider packages and models](./provider-packages-models.md)
