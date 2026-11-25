---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls
---

# VPC Service Controls with Agent Platform

VPC Service Controls creates a service perimeter that restricts API requests to the services it protects, to mitigate data exfiltration from Agent Platform; API access from outside the perimeter is denied by default and allowed only by an applicable access level or ingress rule (Notes). Outbound access of workloads is separate: an Agent Runtime agent deployed before its project joined the perimeter keeps access to the public internet, and the private services access producer network keeps its default internet route until VPC Service Controls for peerings is enabled (Notes). This page also absorbs the short networking index page (see Notes).

## Signature / Usage

### Install PyPI packages in a perimeter: custom container

The perimeter blocks access to the public Python Package Index (PyPI). One option is a containerized component with dependencies built into the image; set `install_kfp_package=False` so the KFP compiler doesn't inject a pip install of `kfp`.

Adapted (not in the official docs): the import and the function's signature and body are filled in, and `base_image` is a placeholder for the image you built (`gcr.io/deeplearning-platform-release/tf-cpu.2-17` in the source); the image must contain a compatible `kfp`, because the component runs `python3 -m kfp.dsl.executor_main` (kfp 2.18.2).

```python
from kfp.dsl import component


@component(
    base_image='LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE',
    install_kfp_package=False,
)
def my_component() -> None:
    pass
```

### Install PyPI packages in a perimeter: Artifact Registry

The source's other option is an Artifact Registry repository in VPC mode: store the Python packages there and name its URL (`https://LOCATION-python.pkg.dev/PROJECT_ID/REPOSITORY/simple`) in the component's `pip_index_urls`. Not in the official docs: `pip_index_urls` only says where pip looks and adds no authentication, and by default `kfp` is installed from the same URLs too, so it must be there, or be turned off with `install_kfp_package=False` and be in the image (kfp 2.18.2, `component_factory.py`). No example is shown; with a custom container (above), nothing is installed at run time. kfp 2.18.2 adds `--trusted-host` to the generated `pip install` only for hosts passed in `pip_trusted_hosts` (`component_factory.make_index_url_options`), not for `pip_index_urls`; don't pass the repository host there, because pip then treats it as trusted "even though it does not have valid or any HTTPS" (`pip install --help`, pip 25.0.1).

## Notes

- Artifacts that, in the source's words, "can't leave your service perimeter" (see the outbound cases below for what stays open):
  - Training data for an AutoML model or custom model
  - Models that you created
  - Models that you searched by using Neural Architecture Search on Agent Platform
  - Requests for online inferences
  - Results from a batch inference request
  - Gemini models
- Agent Platform APIs that you can add to a perimeter (the service names to add are `aiplatform.googleapis.com` and, for Workbench, `notebooks.googleapis.com`; the items below are features they cover, not service names; https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-26):
  - Gemini Enterprise Agent Platform supports the following services and features:
    - Batch inference
    - Datasets
    - Agent Platform Feature Store (Bigtable online serving)
    - Agent Platform Feature Store (optimized online serving) (Deprecated)
    - Generative AI on Gemini Enterprise Agent Platform (Gemini)
    - Model Registry
    - Online inference
    - Open model tuning
    - Semantic governance policy
    - Semantic governance policy engine
    - Vector Search (index creation)
    - Vector Search (index query)
    - Custom training (control plane)
    - Custom training (data plane)
    - Agent Platform Pipelines
    - Private online inference endpoints
    - Colab Enterprise
    - Agent Runtime
    - Managed training clusters
    - Agent Platform sandboxes
  - Notebooks API supports the following service: Gemini Enterprise Agent Platform Workbench
- APIs deployed with private services access (extra networking needed):
  - Vector Search (index query)
  - Custom training (data plane)
  - Agent Platform Pipelines
  - Private online prediction endpoints
- APIs deployed with Private Service Connect interface (extra networking needed):
  - Custom training (data plane)
  - Agent Platform Pipelines
  - Private online inference endpoints
  - Agent Runtime
- Tuning: see the Tuning rows in [security-controls.md](./security-controls.md). Source inconsistency: this page's source lists only the `Gemini 2.5` family, `text-bison for PaLM 2`, `BERT`, `T5` and the `textembedding-gecko` family, which doesn't match that table; the Gemini 2.5 Pro, Flash and Flash-Lite, `text-bison` and `textembedding-gecko` models are past their retirement dates (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).
- Public access: by default Agent Platform APIs are reachable from the internet (IAM permissions are still required). Private Service Connect for Google APIs and Private Google Access don't remove public internet accessibility. When you establish a perimeter and include Agent Platform (`aiplatform.googleapis.com`) in its protected services, all public internet access to your Agent Platform instance (API access from outside) is blocked automatically, and the source says users are denied access "unless they are included in an allowlist". Corrected from the official docs: an access level or an ingress rule allows such a request (https://docs.cloud.google.com/vpc-service-controls/docs/use-access-levels, retrieved 2026-11-25).
- Private access: best practice is the restricted Virtual IP (VIP) with Private Service Connect for Google APIs or Private Google Access so requests reach Google Cloud services without exposure to the internet. Private Service Connect for Google APIs also allows a custom IP address and DNS endpoint name.
- Private services access (for example Pipelines, a Google-managed producer service in a single-tenant project and VPC network connected by VPC Network Peering): the producer network has a default internet route and unrestricted access to Google APIs. Enabling VPC Service Controls for peerings (`gcloud services vpc-peerings enable-vpc-service-controls`) on all supported services in your service networking producer network removes the IPv4 default route (destination `0.0.0.0/0`, next hop default internet gateway); creates Cloud DNS-managed private zones (including `googleapis.com`, `pkg.dev`, `gcr.io` and other domains) authorized for the producer VPC network; and resolves all host names in those zones to `199.36.153.4`, `199.36.153.5`, `199.36.153.6` and `199.36.153.7`. An alternative that doesn't affect existing Google-managed services: deploy a services VPC network with HA VPN to the consumer VPC network, deploy the Google-managed services in it, enable VPC Service Controls for peerings, advertise the private services access subnet as a custom route advertisement from the Cloud Router if on-premises reachability is needed, and update the service networking VPC peering with the export custom routes option.
- PSC interface egress: without VPC Service Controls the Google-managed tenant keeps default internet access, except Agent Runtime, which doesn't provide internet egress (deploy a proxy VM with an RFC 1918 address). With VPC Service Controls the default internet access is blocked (not for an agent deployed before the project joined the perimeter, Limitations below); the recommended path is a proxy server inside the perimeter in an RFC 1918 subnet, a Cloud NAT gateway for the proxy VM, and the proxy (IP address or FQDN) defined in your runtime environment. No proxy is prescribed (examples: Squid, HAProxy, Envoy, TinyProxy). The source asks for "a secure egress path that routes the traffic through your VPC network" and doesn't say what the proxy may reach. Not in the official docs: this path reopens internet egress from inside the perimeter, so before you add it, configure the proxy to allow only the destinations the workload needs and only the workloads that need them, and to deny everything else.
- Pipelines: the perimeter blocks access from Agent Platform to third-party APIs, so PyPI installs fail with `Connection to pypi.org timed out`. The source: "The service account for your Agent Platform environment must have the `iam.serviceAccountUser` role." It doesn't say who needs it on which service account; per IAM, starting a job that runs as a service account needs `iam.serviceAccounts.actAs` (for example `roles/iam.serviceAccountUser`) on that service account, held by the principal that starts it (https://docs.cloud.google.com/iam/docs/service-account-permissions, retrieved 2026-11-25; not in the official docs for Pipelines). For a repository with no public IP address the source says to "Assign permissions to access this repository to the environment's service account" and configure connectivity; reading packages needs a role such as `roles/artifactregistry.reader` ("View and get artifacts", https://docs.cloud.google.com/artifact-registry/docs/access-control) on the repository for the service account the pipeline runs as. The source suggests `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17:latest` as a base layer for your own image.
- Perimeter creation: include all restricted services as a security best practice; alternatively include only the Agent Platform APIs you need.
- Limitations:
  - URL context live fetching is disabled for VPC-SC projects.
  - Data labeling: add labelers' IP addresses to an access level.
  - Workbench custom kernels: configure DNS peering to send requests for `*.notebooks.googleusercontent.com` to the subnet 199.36.153.8/30 (`private.googleapis.com`) instead of 199.36.153.4/30 (`restricted.googleapis.com`).
  - Inference: endpoints must be created after the project is added to the service perimeter. An endpoint created before that (or in a project later removed from the perimeter) fails to accept model deployments, and a shared public endpoint also fails on requests.
  - Agent Runtime: the project must be part of a service perimeter before you deploy the agent. An agent deployed earlier isn't secured by VPC Service Controls and keeps access to the public internet.
  - Model Garden 1-click public (dedicated endpoint) deployments aren't supported in a VPC-SC environment; use a private endpoint that supports VPC Service Controls.
  - Request and response logging isn't available with VPC Service Controls.
- Networking index page (absorbed): the Agent Platform networking documentation covers accessing the Agent Platform API (deployment endpoints, Shared VPC), network access with Agent Platform, accessing services through PSC endpoints, setting up a PSC interface for Agent Platform resources, VPC Service Controls with Agent Platform, and using Private Service Connect to access Agent Platform from on-premises (HA VPN, Cloud NAT).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/networking (retrieved 2026-11-21; networking index page merged here; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes the role as `iam.serviceAccountUser`; the role ID is `roles/iam.serviceAccountUser` (https://docs.cloud.google.com/iam/docs/roles-permissions/iam, retrieved 2026-11-14).
- Omitted: the source's Artifact Registry example, which imports `my_package` without installing it and gives two index URLs; kfp 2.18.2 passes the second as `--extra-index-url`, so a package name could be resolved from either repository (dependency confusion).
- Adapted from the official docs: the source's pipeline component sample has no import and `def my_component(...): ...`, which isn't valid Python; checked with kfp 2.18.2.
- Creating perimeters and Cloud KMS/VPC Service Controls generally is covered by the `gcp-security` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [access-control.md](./access-control.md)
- [cmek.md](./cmek.md)
- [security-controls.md](./security-controls.md)
