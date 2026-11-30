---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/security
---

# AI and ML perspective: Security (pipelines and secure deployment)

Second part of the AI and ML perspective security page: keep AI pipelines secure and robust against tampering, and deploy on secure systems with secure tools and artifacts. "Code that isn't secured can be tampered with, which can lead to data leaks, compliance failure, and disruption of critical business activities."

## Signature / Usage

### Keep AI pipelines secure and robust against tampering

#### Use secure coding practices

Embed security into every stage of the AI lifecycle, from data preprocessing to final application code. "We recommend that you implement AI-specific input and output validation, manage all of your software dependencies, and consistently embed secure coding principles into your development."

- Validate and sanitize inputs and outputs in your code to prevent model manipulation or system exploits:
  - Use Model Armor or fine-tuned LLMs to automatically screen prompts and responses for common risks.
  - Implement data validation (types, formats, ranges) in ingestion and preprocessing scripts; for Gemini Enterprise Agent Platform Pipelines or BigQuery you can use Python.
  - Use coding assistant LLM agents like CodeMender to improve code security. "Keep a human in the loop to validate its proposed changes."
- Manage and secure model API endpoints with Apigee (configurable request validation, traffic control, authentication).
- AI Protection (Security Command Center) helps mitigate risk throughout the AI lifecycle: discover AI inventory; assess it for vulnerabilities; secure AI assets with controls, policies, and protections; manage AI systems with detection, investigation, and response.
- Secure code and artifact dependencies in CI/CD:
  - Artifact Analysis with Artifact Registry to detect known vulnerabilities from open-source dependencies; use and maintain approved library versions; store custom ML packages and vetted dependencies in a private Artifact Registry repository.
  - Binary Authorization in Cloud Build MLOps pipelines: enforce policies that allow deployments only if the code's container images pass security checks.
  - Console dashboards for software supply chain security (sources, builds, artifacts, deployments, runtimes; vulnerabilities in build artifacts, build provenance, Software Bill of Materials (SBOM) lists).
  - Assess maturity with the Supply chain Levels for Software Artifacts (SLSA) framework.
- Embed secure coding principles at every stage:
  - Use Logging with Sensitive Data Protection to control what AI applications and pipeline components log and to hide sensitive data.
  - Least privilege: service accounts used for Agent Platform custom jobs, pipelines, and deployed models must have only the minimum required IAM permissions.
  - Understand the security configurations (VPC and VPC Service Controls) of the environment in which your code runs.

#### Protect pipelines and model artifacts from unauthorized access

Model artifacts and pipelines are intellectual property and their training data contains proprietary information. Store and access them with improved security, with different access levels per artifact by user role.

- Encrypt model artifacts and other sensitive files with Cloud KMS (protects data at rest and in transit even if underlying storage is compromised).
- Store files in Cloud Storage and configure access controls.
- Use Security Command Center security postures to track incorrect or inadequate configurations and drift from defined standards.
- Store model artifacts in Model Registry on Gemini Enterprise Agent Platform for fine-grained access control and encryption at rest; for additional security create a digital signature for packages and containers produced during approved build processes.
- Use models available in Model Garden for enterprise-grade security: Google's proprietary models and third-party models from featured partners.
- IAM for central management of user and group lifecycles and least privilege:
  - Dedicated, least-privilege service accounts for MLOps pipelines. Example: a training pipeline's service account may read data from only a specific Cloud Storage bucket and write model artifacts to Model Registry.
  - IAM Conditions for attribute-based access. Example: a condition lets a service account trigger an Agent Platform pipeline only if the request originates from a trusted Cloud Build trigger.
- Secure deployment pipelines:
  - Use Agent Platform Pipelines to manage MLOps stages (integrates with other services, low-level access control). When re-executing pipelines, perform explainability evaluations (such as feature attributions) and responsible AI checks before deploying model artifacts. These checks can help detect or prevent: unauthorized changes (which can indicate model tampering); cross-site scripting (XSS), which can indicate compromised container images or dependencies; insecure endpoints, which can indicate misconfigured serving infrastructure.
  - Secure model interactions during inference with private endpoints based on Private Service Connect, with prebuilt or custom containers; create model signatures with a predefined input and output schema.
  - Automate code change tracking with Git integrated with robust CI/CD pipelines.
- See also Secure AI Framework (SAIF): https://cloud.google.com/use-cases/secure-ai-framework

#### Enforce lineage and tracking

Lineage and tracking of AI and ML assets help meet regulatory compliance requirements; they provide extensive change records for data, models, and code, and model provenance provides transparency and accountability.

- Agent Platform ML Metadata: track lineage of models, datasets, and artifacts that are automatically encrypted at rest; log metadata about data sources, transformations, model parameters, and experiment results.
- Knowledge Catalog: track lineage of pipeline artifacts from Agent Platform Pipelines and search model and dataset resources; track individual pipeline artifacts for debugging, troubleshooting, or root cause analysis. To track the entire MLOps pipeline including artifact lineage, use Agent Platform ML Metadata (which also lets you analyze resources and runs). Model Registry applies and manages versions of each stored model.
- Enable audit logs for Agent Platform to track API calls and administrative actions; analyze them with Observability Analytics (who accessed or modified data and models, and when); logs can be routed to third-party destinations.

### Deploy on secure systems with secure tools and artifacts

Run code and models in a secure environment with robust access control and security assurances for tools and artifacts. Stringent access controls help to mitigate model tampering, protect training data from privacy violations, maintain service uptime and regulatory compliance, and build user trust.

#### Train and deploy models in a secure environment

Train in managed services such as Cloud Run, Google Kubernetes Engine (GKE), and Managed Service for Apache Spark, or Agent Platform serverless training.

- Environment and perimeters:
  - Isolate training environments and limit access with dedicated projects or VPCs for training.
  - Use Shielded VM or confidential computing for training workloads to protect sensitive data and code during execution.
  - Use VPCs, firewalls, and security perimeters to secure network infrastructure and control access to deployed models.
- Gemini Enterprise Agent Platform Managed Training:
  - Set up a Private Service Connect interface so custom jobs communicate privately with other authorized Google Cloud services and are not exposed to public traffic.
  - Use a private IP address for connecting to training jobs for more network security and lower latency than a public IP address.
- GKE or Cloud Run custom environments:
  - GKE: use appropriate network policies, pod security policies, and access controls; use trusted and verified container images for training workloads; scan container images for vulnerabilities with Artifact Analysis.
  - Protect from container escapes and other attacks with runtime security measures for Cloud Run functions, plus GKE Sandbox and workload isolation.
  - Follow the GKE security overview best practices and the Cloud Run security design overview.
- Managed Service for Apache Spark for training: follow its security best practices.
- Secure the deployment:
  - Use Model Registry when deploying models. For containerized models use GKE Sandbox and Container-Optimized OS to enhance security and isolate workloads. Restrict access to Model Garden models by user roles and responsibilities.
  - Secure model APIs with Apigee or API Gateway: API keys, authentication, authorization, and rate limiting to prevent abuse.
  - For prediction use Gemini Enterprise Agent Platform Inference. To prevent exfiltration, protect private endpoints with VPC Service Controls perimeters; private endpoints give access to models within a VPC network. "IAM isn't directly applied to the private endpoint, but the target service uses IAM to manage access to the models." For online prediction, "we recommend that you use Private Service Connect."
  - Enable Cloud Audit Logs for Agent Platform to track API calls related to model deployment (endpoint creation, model deployment, configuration updates).
  - Extend infrastructure to edge locations with Google Distributed Cloud; Distributed Cloud air-gapped needs no connectivity to Google Cloud.
  - Use Assured Workloads to standardize deployments and help ensure compliance with regulatory and security needs.

#### Follow SLSA guidelines for AI artifacts

Follow the SLSA guidelines for AI-specific artifacts such as models and software packages. SLSA is a security framework designed to improve the integrity of software artifacts and help prevent tampering. Benefits: increased trust in AI and ML artifacts (traceable to source); reduced risk of supply chain attacks (injected malicious code, compromised build processes); enhanced security posture.

1. Understand SLSA levels (higher levels provide more integrity).
2. Assess your current level against the SLSA framework.
3. Set your target level based on risk tolerance, security requirements, and criticality of the systems.
4. Implement SLSA requirements: source control (Git for code and configuration); build process (a service that helps secure builds like Cloud Build, scripted or automated); provenance generation (metadata on how artifacts were built: build process, source code, dependencies, via ML Metadata tracking); artifact signing; vulnerability management (regular scanning with Artifact Analysis); deployment security.
5. Continuous improvement: monitor and improve to address new threats and strive for higher SLSA levels.

#### Use validated prebuilt container images

- Isolate tasks with different dependency management into different containers (for example feature engineering, training or fine-tuning, and inference) to prevent a single point of failure for MLOps stages and give ML engineers flexibility.
- Maintain a central repository of verified and trusted base platform images: a centralized platform team builds and manages standardized base containers; extend the Agent Platform prebuilt container images for AI and ML and manage them in a central repository (custom containers are also supported). For smaller models, you can reduce inference latency by loading models in containers.
- Container management: Artifact Registry (IAM access control, integrated observability and vulnerability assessment, container scanning); run continuous integration and build container images with Cloud Build, where dependency issues can be highlighted; use Binary Authorization to deploy only images built by Cloud Build, and deploy images built by Cloud Build in Artifact Registry to help prevent supply chain attacks; integrate automated testing tools such as SonarQube, PyLint, or OWASP ZAP; use a container platform like GKE or Cloud Run optimized for GPU or Cloud TPU and consider vulnerability scanning options for containers in GKE clusters.

#### Consider Confidential Computing for GPUs

Confidential Computing protects *data in use* by encrypting data during processing; it helps protect sensitive training data and model parameters from unauthorized access, including from privileged cloud users or attackers who gain access to underlying infrastructure. To decide whether you need it, consider data sensitivity, regulatory requirements, and potential risks.

- General-purpose AI and ML workloads: Confidential VM instances with NVIDIA T4 GPUs (hardware-based encryption of data in use).
- Containerized workloads: Confidential Google Kubernetes Engine Nodes.
- Verify the attestation reports that Confidential VM provides, to ensure the workload runs in a genuine and secure enclave.
- Monitor Confidential Computing resources and Confidential GKE Nodes with Monitoring and Logging.

## Options / Props

| Recommendation | Google Cloud products the source names |
|----------------|----------------------------------------|
| Input / output validation | Model Armor, CodeMender, Apigee, AI Protection |
| Dependency and supply chain security | Artifact Analysis, Artifact Registry, Binary Authorization, Cloud Build, SLSA, SBOM dashboards |
| Artifact protection | Cloud KMS, Cloud Storage, Model Registry, Model Garden, IAM and IAM Conditions, Security Command Center security postures |
| Lineage and tracking | Agent Platform ML Metadata, Knowledge Catalog, Cloud Audit Logs, Observability Analytics |
| Secure training and deployment | dedicated projects / VPCs, Shielded VM, confidential computing, Private Service Connect interface, private IP, GKE Sandbox, Container-Optimized OS |
| Secure serving | Private Service Connect private endpoints, VPC Service Controls, Apigee, API Gateway, Assured Workloads, Google Distributed Cloud |
| Confidential Computing | Confidential VM with NVIDIA T4 GPUs, Confidential GKE Nodes, attestation |

## Notes

- Policy Controller lifecycle: the PodSecurityPolicy note below names Policy Controller as a migration target. The GKE documentation (https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-30) states that "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don't support Policy Controller." For long-lived Pod-level controls, prefer the PodSecurity admission controller, or migrate admission policies to Kubernetes ValidatingAdmissionPolicies or self-managed OPA Gatekeeper as that page describes. Policy Controller is covered by gcp-gke.
- Model Monitoring scope: the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) states that "Model Monitoring lets you run monitoring jobs as needed or on a regular schedule to track the quality of your tabular models" and that "Model Monitoring v2 is in Preview" (v1 is generally available). Do not assume that Model Monitoring v2 is generally available or that it covers non-tabular or generative models; for generative AI, use the Gen AI evaluation service and Cloud Monitoring metrics. Model Monitoring is covered by gcp-agent-platform-ml.
- Source inconsistency: the source says "a condition allows a service account to trigger a Agent Platform pipeline only if the request originates from a trusted Cloud Build trigger"; the IAM Conditions attribute reference (https://docs.cloud.google.com/iam/docs/conditions-attribute-reference, retrieved 2026-11-30) lists the supported condition attributes as resource attributes (service, type, name, tags), principal attributes (type, subject) and request attributes (access levels, API attributes, date/time, destination IP/port, forwarding rule, URL path/host), and none of them identifies the Cloud Build trigger that started a request. An IAM condition cannot tell a call from a trusted trigger apart from another call by the same service account. Instead, give the trigger its own user-specified service account (https://docs.cloud.google.com/build/docs/securing-builds/configure-user-specified-service-accounts, retrieved 2026-11-30), grant that service account only the pipeline permissions it needs, and restrict who can use or impersonate it and who can edit the trigger. IAM Conditions are covered by gcp-foundation and Cloud Build by gcp-devops.
- Source inconsistency: the source says that explainability evaluations (such as feature attributions) and responsible AI checks can help detect or prevent "Cross-site scripting (XSS), which can indicate compromised container images or dependencies" and "Insecure endpoints, which can indicate misconfigured serving infrastructure"; the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) describes feature attribution as measuring "the change in contribution of features to a model's inference compared to a baseline". Feature attributions and responsible AI checks evaluate model behavior; they do not test for XSS, scan container images or check endpoint authentication and network settings. Keep those as separate checks: output encoding and application security testing for XSS, vulnerability scanning of container images (Artifact Analysis), and review of the serving endpoint configuration (for example private endpoints and IAM). Explainable AI is covered by gcp-agent-platform-ml and Artifact Analysis by gcp-security.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Split from the same source page as [security-goals-and-data.md](./security-goals-and-data.md); this page covers the sections "Keep AI pipelines secure and robust against tampering" and "Deploy on secure systems with secure tools and artifacts".
- Source inconsistency: the source says to use Confidential VM instances "with NVIDIA T4 GPUs"; the Confidential VM supported-configurations documentation (https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/supported-configurations, retrieved 2026-11-30) lists NVIDIA Confidential Computing on A3 High machine types with H100 GPUs (and G4) and does not list T4 among the GPU-capable Confidential VM machine types, and the accelerator-optimized machines documentation (https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines, retrieved 2026-11-30) marks the NVIDIA T4 as approaching end of support. An implementer must not assume a Confidential VM with a T4 GPU is available and must check the supported machine types and zones first. Confidential VM is covered by gcp-compute.
- PodSecurityPolicy: the source recommends "pod security policies" for GKE; the GKE documentation (https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/podsecuritypolicy, retrieved 2026-11-30) states that "PodSecurityPolicy (beta) is deprecated in Kubernetes version 1.21 and removed in version 1.25" and that "For Google Kubernetes Engine (GKE) clusters running version 1.25 or later, you can no longer use PodSecurityPolicy". For Pod-level security controls it recommends the PodSecurity admission controller (Pod Security Standards) or Policy Controller with the Pod Security Policy bundle (Policy Controller is deprecated and reaches end of support on December 31, 2027; see the Policy Controller lifecycle note). GKE is covered by gcp-gke.
- Apigee is covered by `gcp-apigee` (planned) and API Gateway by `gcp-api-management` (planned).
- Product-level setup belongs to the product skills: `gcp-devops` (Cloud Build, Artifact Registry, Binary Authorization), `gcp-security` (KMS, Binary Authorization), `gcp-gke`, `gcp-run`, `gcp-compute` (Confidential VM), `gcp-agent-platform-ml`.

## Related

- [security-goals-and-data.md](./security-goals-and-data.md)
- [security-inputs-and-outputs.md](./security-inputs-and-outputs.md)
- [ai-ml.md](./ai-ml.md)
