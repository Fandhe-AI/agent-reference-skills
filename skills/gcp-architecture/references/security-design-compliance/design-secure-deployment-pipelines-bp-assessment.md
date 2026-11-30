---
source: https://docs.cloud.google.com/architecture/design-secure-deployment-pipelines-bp
---

# Design secure deployment pipelines: architecture and security objectives

Best practices for designing deployment pipelines (applications, configuration, infrastructure as code) based on confidentiality, integrity and availability requirements. This part covers the pipeline models, the attacks on pipelines, and how to categorize the sensitivity of data, applications and cloud resources and constrain pipeline use. Availability, confidentiality and integrity practices are in the companion page.

## Signature / Usage

### What a deployment pipeline is

- "A deployment pipeline is an automated process that takes code or prebuilt artifacts and deploys them to a test environment or a production environment."
- Intended for DevOps and security engineers.
- Pipelines are often part of a larger CI/CD workflow and are typically implemented with one of two models (see table below).
- Benefits over manual deployments: increased efficiency (no manual work), increased reliability (fully automated and repeatable), increased traceability (all deployments trace to code changes or input artifacts).

### What pipelines need access to

- Infrastructure pipelines (for example Terraform) might need to create, modify or delete resources such as VM instances, subnets or Cloud Storage buckets.
- Application pipelines might need to upload container images to Artifact Registry and deploy new versions to App Engine, Cloud Run or Google Kubernetes Engine (GKE).
- Configuration pipelines might need to modify VM instance metadata, Kubernetes configurations or data in Cloud Storage.

### Attacks on insecure pipelines

- **Pipeline poisoning attacks**: a bad actor compromises the deployment pipeline, its configuration or its underlying infrastructure and uses the pipeline's access to Google Cloud to perform malicious actions.
- **Supply chain attacks**: a bad actor compromises or replaces pipeline input, including source code, libraries or container images.
- Looking only at allow and deny policies of Google Cloud resources in isolation is insufficient; consider the entire graph of systems that directly or indirectly grant access to a resource:
  - the deployment pipeline, its CI/CD system and underlying infrastructure;
  - the source code repository, its servers and infrastructure;
  - input artifacts, their storage locations and infrastructure;
  - systems that produce the input artifacts, and their infrastructure.
- Complex input graphs make it difficult to identify user access to resources and systemic weaknesses. The practices help manage the size of the graph and reduce the risk of lateral movement and supply chain attacks.

### Assess security objectives

- Resources vary in sensitivity (business critical or confidential vs ephemeral or test-only). The more sensitive the resources, the more you should focus on securing the pipeline.
- Resources accessed by pipelines: applications (Cloud Run, App Engine), cloud resources (VM instances, Cloud Storage buckets), data (Cloud Storage objects, BigQuery records, files).
- Dependencies affect sensitivity: an application that accesses highly sensitive data should typically be treated as highly sensitive; a bucket containing sensitive data should typically be treated as sensitive.
- Assess the sensitivity of data first, then the dependency chain (cloud resources and applications).

### Categorize the sensitivity of your data

Three objectives; ask what would happen if the pipeline was breached:

- **Confidentiality**: protect data from unauthorized access. How damaging would disclosure to a bad actor or a public leak be?
- **Integrity**: protect data against unauthorized modification or deletion. How damaging would modification or deletion by a bad actor be?
- **Availability**: ensure authorized people and systems can access the data. How damaging would disruption of data access be?

Use security categories (FIPS-199 suggests four): High (damage would be severe or catastrophic), Moderate (serious), Low (limited), Not applicable. "Depending on your environment and context, a different set of categories could be more appropriate."

Examples from the source (confidentiality x integrity):

- Low confidentiality: low integrity = test data; moderate = public web server content, policy constraints for your organization; high = container images, disk images, application configurations, access policies (allow and deny lists), liens, access-level data.
- Medium confidentiality: low integrity = internal web server content; moderate = audit logs; high = application configuration files.
- High confidentiality: low integrity = usage data and personally identifiable information; moderate = secrets; high = financial data, KMS keys.

### Categorize applications based on the data that they access

- When an application accesses sensitive data, the application and its pipeline can become sensitive.
- Initial category per objective (confidentiality, integrity, availability): the highest category of any data accessed.
- Additional factors: two low-confidentiality data sets might reveal new insights when combined, so an application with access to both might need medium or high confidentiality; if access to high-integrity data is read only, high-integrity might be too strict.
- Formalized approach: NIST SP 800-60 Vol. 2 Rev1.

### Categorize cloud resources based on the data and applications they host

- Applications are hosted by App Engine services, VM instances, GKE clusters; data by persistent disks, Cloud Storage buckets, BigQuery datasets.
- A Cloud Run service and its pipeline should be considered as sensitive as the application it hosts.
- Initial category per objective: the highest category of any data or application hosted.
- "Don't be too strict": if you encrypt highly confidential data, treat the encryption key as highly confidential but you can use a lower category for the resource containing the data; with redundant copies of data or redundant application instances, the resource category can be lower than the category of what it hosts.

### Constrain the use of deployment pipelines

- Practical limits: an existing CI/CD system may limit the achievable security level (limited controls, less secure infrastructure than some production environments); securing all components of new infrastructure to the most stringent level may not be cost effective.
- Set constraints on which scenarios should and shouldn't use deployment pipelines. The most sensitive deployments are often better handled outside a pipeline: manual, using a privileged session management or privileged access management system, or something else such as tool proxies.
- Compare required access controls with SCM and CI/CD capabilities: Do they support the necessary access controls and approval mechanisms? Are the controls protected from being subverted if bad actors attack the underlying infrastructure? Is the configuration that defines the controls appropriately secured?

## Options / Props

### Pipeline models

| Model | How it works | Resulting architecture |
|---|---|---|
| Push model | Central CI/CD system such as Jenkins or GitLab (on Google Cloud, on-premises or another cloud); often the same system manages multiple pipelines | Centralized: a few CI/CD systems manage a potentially large number of resources or applications (for example one Jenkins or GitLab instance for the entire production environment) |
| Pull model | An agent deployed alongside the resource (for example in the same Kubernetes cluster) pulls artifacts or source code from a central location and deploys locally; each agent manages one or two resources | Decentralized: a potentially large number of single-purpose agents |

### Access controls by resource category

| Category of resource | Access controls |
|---|---|
| Low | No approval required |
| Moderate | Team lead must approve |
| High | Multiple leads must approve and actions must be recorded |

### Constraints by resource category

| Category of resource | Constraints |
|---|---|
| Low | Deployment pipelines can be used, and developers can self-approve deployments. |
| Moderate | Deployment pipelines can be used, but a team lead has to approve every commit and deployment. |
| High | Don't use deployment pipelines. Instead, administrators have to use a privileged access management system and session recording. |

## Notes

- Source: https://docs.cloud.google.com/architecture/design-secure-deployment-pipelines-bp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The "Pipeline models" table in Options / Props summarizes the source's prose; the source has no such table. The two "by resource category" tables are the source's own.
- The source's "What's next" links to IAM best practices for service accounts in deployment pipelines; service account and IAM setup belongs to the gcp-foundation skill and CI/CD tooling to gcp-devops (plain-text references only).

## Related

- [design-secure-deployment-pipelines-bp-controls.md](./design-secure-deployment-pipelines-bp-controls.md)
