---
source: https://docs.cloud.google.com/architecture/migration-to-gcp-deploying-your-workloads
---

# Migrate to Google Cloud: Deploy your workloads

The deployment phase is the third phase of the migration to Google Cloud, where you design a deployment process for your workloads. This page reviews four deployment process types, in order of flexibility, automation and complexity, and criteria for choosing one. It applies to migrations from on-premises, private hosting or another cloud provider, and to evaluating a migration.

## Signature / Usage

### Planning the deployment phase

- Evaluate the deployment process types first. You can start with a targeted process and move to a more complex one later; this can give quicker results but can cause friction later, because you absorb technical debt accumulated with the targeted process (for example, moving from fully manual deployments to an automated solution may require managing upgrades to your deployment pipeline and apps).
- Implementing different deployment process types per workload adds flexibility but can increase complexity: you might need expertise, tooling and resources tailored to each process.

### Deploy manually

- Fully non-automated provisioning, configuration and deployment. There may be specifications and checklists, but no automated check or enforcement. "A manual process is prone to human error, not repeatable, and its performance is limited by the human factor."
- Useful, for example, to quickly instrument an experiment in a sandboxed environment, especially early in a migration when you may lack expertise in automation tools.
- May be the only option for bare metal environments without management APIs, or a legacy virtualized infrastructure that doesn't support automation (this limitation isn't the case with Google Cloud).
- "We recommend that you avoid a fully manual deployment unless you have no other option."
- Tools: Google Cloud console, Cloud Shell, Cloud APIs, Google Cloud CLI.

### Deploy with configuration management tools (CM tools)

- Configure an environment in a repeatable and controlled way; tools include plugins and modules for common operations and let you focus on the end state. Prefer predefined modules and plugins to avoid extra development and maintenance burden; extension systems exist if needed.
- Can also provision infrastructure and implement a deployment process. Better than fully manual because it is repeatable, controlled and auditable.
- Downsides: CM tools aren't designed for provisioning or deployment tasks. They usually lack built-in features to detect and manage differences between the real-world and wanted state of infrastructure, or rich deployment processes such as zero-downtime or blue-green deployments. Implementing these via extensions adds effort and complexity.
- Tools: Ansible, Chef, Puppet, SaltStack.
- A basic process can create a Compute Engine instance, install software and deploy workloads. To reduce configuration time, run CM tools to produce a template such as an OS image (for example, using Cloud Build to build Compute Engine images). Such images are often called golden images or silver images, both immutable templates such as OS images created for your runtime environments; the difference is the amount of work a deployment process must complete before the images can run a workload:
  - **Golden image**: a template that you create for your runtime environments or prepare from a base template. It includes all data and configuration information the runtime environments need to accomplish their assigned tasks. You can prepare several types of golden images for different tasks; synonyms for golden image types include flavors, spins and archetypes.
  - **Silver image**: a template created by applying minimal changes to a golden image or a base template. Runtime environments running a silver image complete their provisioning and configuration upon the first boot, according to the needs of the use cases they must support.

### Deploy by using container orchestration tools

- Use if workloads are already containerized, or can be and you plan to invest in it. The tool manages the underlying infrastructure and provides building blocks for deployment logic, including logic for scaling and upgrading, and abstractions that generalize processes across environments. You can start using them in your current environment and port them to the target environment; early adoption builds experience useful for the migration.
- If containerizing, analyze each workload: ensure containerization is possible and assess the potential benefits. If the pitfalls outweigh the benefits, use an orchestration tool only if teams are already committed and you don't want to manage heterogeneous environments.
- Example: data warehouse solutions aren't typically deployed using container orchestration tools, because they aren't designed to run in ephemeral containers.
- On Google Cloud: Google Kubernetes Engine (GKE); for a serverless environment, Cloud Run.

### Deploy automatically

- Fully automated deployment minimizes human errors and consolidates, streamlines and standardizes processes; manual approval steps can be inserted, but every step is automated.
- Typical pipeline: 1. Code review. 2. Continuous integration (CI). 3. Artifact production. 4. Continuous deployment (CD), with eventual manual approvals.
- Each step can be automated independently, so you can migrate gradually or implement a new process directly in the target environment. You need testing and validation in each step, not just code review or CI.
- Code review: assess each change; source code tools often support creating reviews by modified area; run linters and static analyzers.
- CI: automatically run tests, evaluate results, notify about issues; test-driven development gives complete test coverage.
- Artifact production: automate creation of deployment artifacts and validate them, for example a vulnerability scan with approval only if no vulnerabilities are found (Artifact Registry can scan artifacts for known vulnerabilities).
- CD: deploy approved artifacts to the target environment; each runtime environment can have its own logic, for example automatic deployment to development, quality assurance and pre-production, with manual review and approval by the production control team for production.
- "Implementing this process isn't a trivial task": have a clear view of expected benefits, costs and whether team knowledge is sufficient.
- On Google Cloud: Cloud Deploy.

## Options / Props

| Process type | Tools named | Main trade-off |
|---|---|---|
| Deploy manually | Google Cloud console, Cloud Shell, Cloud APIs, Google Cloud CLI | Error prone, not repeatable; avoid unless no other option |
| Deploy with CM tools | Ansible, Chef, Puppet, SaltStack | Repeatable and auditable, but not designed for provisioning or rich deployment (blue-green, zero downtime) |
| Deploy by using container orchestration tools | GKE, Cloud Run | Needs containerizable workloads; abstracts environments |
| Deploy automatically | Cloud Deploy, Artifact Registry (scanning) | Best for structured, auditable process; non-trivial to implement |

## Notes

- The table in Options / Props summarizes the source's prose; the source has no such table.
- Product-level setup of Cloud Deploy, Cloud Build and Artifact Registry belongs to the `gcp-devops` skill; GKE to `gcp-gke`; Cloud Run to `gcp-run`.
- Source inconsistency: the source says "Artifact Registry to scan your artifacts for known vulnerabilities"; the Artifact Registry documentation (https://docs.cloud.google.com/artifact-registry/docs/protect-artifacts, retrieved 2026-11-30) states that automatic vulnerability scanning is done by Artifact Analysis and applies to container images, scanning on upload and monitoring continuously for new vulnerabilities. The Artifact Analysis documentation (https://docs.cloud.google.com/artifact-analysis/docs/container-scanning-overview, retrieved 2026-11-30) states that "Artifact Analysis continues to scan images and packages as long as they have been pulled within the last 30 days. After 30 days, metadata for scanned images and packages will no longer be updated, and the results will be stale", that stale metadata is archived after more than 90 days, and that "You can re-scan an image with stale or archived metadata by pulling that image" (refreshing can take up to 24 hours). The 30-day period counts from the last pull, not only from the push; images that are not pulled for 30 days have stale results, so pull or re-scan an image before using its results as an approval gate. Do not assume that every artifact type stored in Artifact Registry is scanned; check that your artifacts are container images before relying on scanning as an approval gate. Artifact Registry is covered by gcp-devops.
- Source: https://docs.cloud.google.com/architecture/migration-to-gcp-deploying-your-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [automated-containerized-deployments.md](./automated-containerized-deployments.md)
- [optimizing-your-environment.md](./optimizing-your-environment.md)
