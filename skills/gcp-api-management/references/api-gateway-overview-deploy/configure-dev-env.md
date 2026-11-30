---
source: https://docs.cloud.google.com/api-gateway/docs/configure-dev-env
---

# Configure the API Gateway development environment

Prepare gcloud, enable the required services and configure the service account used to create API configs. This page also covers the "About the API Gateway development environment" twin (console, gcloud CLI, client libraries).

## Signature / Usage

### Prepare the Google Cloud CLI

```bash
gcloud components update
```

```bash
gcloud auth login
```

```bash
gcloud config set project PROJECT_ID
```

### Enable the required services

```bash
gcloud services enable apigateway.googleapis.com
gcloud services enable servicemanagement.googleapis.com
gcloud services enable servicecontrol.googleapis.com
```

### Grant the Service Account User role

```bash
gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_EMAIL \
--member user:USER_EMAIL \
--role roles/iam.serviceAccountUser
```

`SERVICE_ACCOUNT_EMAIL` has the format `SA_NAME@PROJECT_ID.iam.gserviceaccount.com`; `USER_EMAIL` is the user's email address. Example:

```bash
gcloud iam service-accounts add-iam-policy-binding my-service-account@my-project.iam.gserviceaccount.com \
--member user:myemail@email.com \
--role roles/iam.serviceAccountUser
```

### Create an API config with the service account

```bash
gcloud api-gateway api-configs create CONFIG_ID \
--api=API_ID --openapi-spec=API_DEFINITION \
--backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

With a default service account that has the necessary permissions, `--backend-auth-service-account` can be omitted:

```bash
gcloud api-gateway api-configs create CONFIG_ID \
  --api=API_ID --openapi-spec=API_DEFINITION 
```

## Options / Props

### Required services

| Name | Service name |
|---|---|
| API Gateway API | `apigateway.googleapis.com` |
| Service Management API | `servicemanagement.googleapis.com` |
| Service Control API | `servicecontrol.googleapis.com` |

### Backend roles for the gateway service account

| Backend | Requirement |
|---|---|
| Cloud Function | **Cloud Functions Invoker** |
| Cloud Run | **Cloud Run Invoker** |
| App Engine | Follow "Set up IAP access" to grant the gateway's service account the **IAP-secured Web App User** role |

### Development environment interfaces

| Interface | Description |
|---|---|
| Google Cloud console | Web-based GUI; work happens in the context of a project |
| Command-line interface (`gcloud`) | Manages the development workflow and Google Cloud resources; Cloud Shell is also available |
| Client libraries | App APIs (service access) and Admin APIs (resource management) |

### Cloud Shell features listed in the source

| Feature |
|---|
| A temporary Compute Engine virtual machine instance |
| Command-line access to the instance from a web browser |
| A built-in code editor |
| 5 GB of persistent disk storage |
| Pre-installed Google Cloud CLI and other tools |
| Language support for Java, Go, Python, Node.js, PHP, Ruby and .NET |
| Web preview functionality |
| Built-in authorization for access to Google Cloud Console projects and resources |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/configure-dev-env (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/api-gateway/docs/about-dev-env (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Prerequisite: a Google Cloud project in which you have the **Editor** or **Owner** role. After the initial deployment, you can grant the more restrictive **Service Config Editor** role to a user, group or service account. The source presents Editor / Owner as a prerequisite; prefer a disposable project for trials.
- The user creating or updating an API config or gateway needs `iam.serviceAccounts.actAs` on the service account object (included in the Service Account User role). The source recommends a separate service account in the same project, with only the permissions needed to reach the backend.
- Default service account: for Compute Engine it is identified by `PROJECT_NUMBER-compute@developer.gserviceaccount.com`.
- OIDC: requests from API Gateway to authenticated backends use OpenID Connect tokens signed by the gateway's service account. Confirm the backend accepts OIDC tokens; Cloud Run functions, Cloud Run and Identity-Aware Proxy provide this option.
- The source also shows the Console steps for enabling services and granting roles. For the client library, the source points to the API Gateway "APIs and reference" page.
- `gcloud api-gateway api-configs create` checked against gcloud 593.0.0 help: `--api`, `--openapi-spec`, `--backend-auth-service-account` exist in GA.
- Service accounts, IAM and Service Usage are covered by `gcp-foundation`; IAP by `gcp-security`; Cloud Run and Cloud Run functions by `gcp-run`.

## Related

- [creating-api.md](./creating-api.md)
- [creating-api-config.md](./creating-api-config.md)
- [api-access-and-backend-security.md](./api-access-and-backend-security.md)
