---
source: https://docs.cloud.google.com/endpoints/docs/grpc/deploy-endpoints-config
---

# Deploying the Endpoints configuration (gRPC)

After you configure the `.proto` file and the gRPC API configuration file, deploy them with `gcloud endpoints services deploy` so that Cloud Endpoints can manage your API. The command uses Service Infrastructure, Google's foundational services platform used by Endpoints and other services to create and manage APIs and services.

## Signature / Usage

### Prepare gcloud

```bash
gcloud components update
```

```bash
gcloud auth login
```

```bash
gcloud auth application-default login
```

The last command is needed only if you will deploy the API backend to Kubernetes or Kubernetes Engine; it acquires user credentials for Application Default Credentials. For GKE, `kubectl` also authenticates through `gke-gcloud-auth-plugin`. Check that the plugin is installed, and install it if the check fails (for gcloud CLI installs from apt or yum, see the `gcp-gke` skill for the package names):

Adapted (not in the official docs): the plugin check and installation are added from the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl).

```bash
gke-gcloud-auth-plugin --version
```

Adapted (not in the official docs): added from the same GKE page.

```bash
gcloud components install gke-gcloud-auth-plugin
```

### Deploy the configuration

```bash
gcloud config list project
```

```bash
gcloud config set project YOUR_PROJECT_ID
```

```bash
gcloud endpoints services deploy api_descriptor.pb api_config.yaml
```

```text
Service Configuration [CONFIG_ID] uploaded for service [bookstore.endpoints.example-project.cloud.goog]
```

### Deploy multiple YAML files

```bash
gcloud endpoints services deploy api_descriptor.pb api_config.yaml api_config_http.yaml
```

## Options / Props

### Prerequisites

| Requirement | Detail |
|-------------|--------|
| Google Cloud project | You have the **Editor** or **Owner** role; after the initial deployment you can grant the more restrictive **Service Config Editor** role |
| Tools | gRPC and the gRPC tools installed |
| Configuration | Service name chosen, protocol buffer configured, gRPC service configuration file configured |
| Custom domain | A custom domain name (such as `example.com`) must be verified before you can deploy the gRPC configuration files |

### Service configuration ID and rollout

| Item | Detail |
|------|--------|
| `CONFIG_ID` | unique service configuration ID, a date stamp followed by a revision number (for example `2017-02-13r0`); a second deployment on the same day increments the revision number |
| `rollout=managed` | ESP uses the latest deployed service configuration; up to 5 minutes after you deploy, ESP detects the change and begins using it, with no restart or redeploy of ESP; recommended instead of a specific configuration ID |
| Conflicting values in multiple YAML files | the values in the last specified file override the others |

## Notes

- Confirm that the default project is the one you want before deploying; check the project ID returned by `gcloud config list project` so that the service is not created in the wrong project. Deploying changes the service configuration of the project, so try it in a disposable project first.
- The gcloud command supports only one proto descriptor file, and it has to be the first file in the arguments. If you have multiple gRPC services in different proto files, use the `protoc` command-line tool to combine them into one descriptor file.
- Redeploy whenever you change the `.proto` or the service configuration YAML so ESP has the latest configuration. You can grant a user, service account, or group a role that allows redeploying the configuration (see "Granting and revoking access to the API").
- If you get an error, see "Troubleshooting Endpoints configuration deployment" in the Endpoints docs.
- The IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists `servicemanagement.services.create` (the permission the first deployment needs to create the managed service, see [troubleshoot-config-deployment.md](https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-config-deployment)) in Service Management Editor (`roles/servicemanagement.editor`) and Service Management Administrator (`roles/servicemanagement.admin`), so the basic Editor / Owner roles are not the only roles with this permission. Not verified: whether these roles alone are enough for the first deployment.
- The source also shows `gcloud config set project [YOUR-PROJECT-ID]`; that block is omitted because the square brackets are a shell glob and the equivalent `YOUR_PROJECT_ID` form is shown above.
- Distance: Service Management / Service Control machine-generated REST and IAM pages are in `gcp-foundation`; the `gcloud endpoints services deploy` reference is in the machine-generated gcloud `endpoints` pages of this skill (https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/services/deploy).
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/deploy-endpoints-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source runs `gcloud auth application-default login` to acquire user credentials for Application Default Credentials and says "The user credentials are needed to authorize `kubectl`." The GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says that `kubectl` and other clients require `gke-gcloud-auth-plugin` and that the plugin is mandatory for Kubernetes 1.26 and later clients; Application Default Credentials alone do not set it up. The page adds the plugin check and installation (the `gcloud components install COMPONENT-IDS` syntax matches the gcloud 593.0.0 help).

## Related

- [configure-endpoints.md](./configure-endpoints.md)
- [grpc-service-config.md](./grpc-service-config.md)
- [set-up-cloud-run-espv2.md](./set-up-cloud-run-espv2.md)
