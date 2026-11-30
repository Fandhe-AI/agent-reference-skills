---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-automated-containerized-deployments
---

# Migrate to Google Cloud: Migrate from manual deployments to automated, containerized deployments

A migration path from manual (or configuration-management) deployments to automated, containerized deployments on Google Cloud, using cloud-native tools and managed services. The recommended path has two steps: deploy by using container orchestration tools, then deploy automatically. Each step follows the migration framework: assess, plan and build a foundation, deploy, optimize.

## Signature / Usage

### Before starting

- Evaluate the scope of the migration and the state of current deployment processes, and set expectations and goals. Your starting point is either manual deployments or deployments with configuration management (CM) tools.
- "It's hard to move from manual deployments directly to fully automated and containerized deployments." Recommended steps: 1. Deploy by using container orchestration tools. 2. Deploy automatically.
- You can stop earlier if the benefits of the next step don't outweigh the costs (for example, stop after container orchestration if you don't plan to deploy automatically).
- During transitions you might use different deployment processes at once; you don't need one option for all workloads (for example a hybrid: some workloads with CM tools, others with container orchestration).
- Migration can run in iterations (some workloads first); each iteration follows the framework: 1. Assess and discover workloads and data. 2. Plan and build a foundation. 3. Migrate workloads and data. 4. Optimize. Validate each step of the plan and have a rollback strategy (see "Best practices for validating a migration plan").

### Step 1: Migrate to container orchestration tools

Design and implement a deployment process for containerized workloads with a tool such as Kubernetes. If workloads aren't containerized, containerizing takes significant effort; not all are suitable (not cloud-ready or ready for containerization, or unable to support it for technical or licensing reasons).

#### Assess and discover your workloads

- Build an inventory of artifacts you produce and deploy, with dependencies on other systems and artifacts, using the expertise of the teams that built the current processes.
- Evaluate test coverage of each artifact; have proper coverage for all artifacts before moving on (manual testing negates automation benefits). Adopt a methodology like test-driven development.
- Consider how many versions of artifacts are in production (a model supporting several versions may be needed) and the branching strategy plus the broader collaboration processes (a flexible branching strategy not matched in the communication process can reduce team efficiency).
- Make artifacts more efficient and suitable for containerization by assessing: common parts (consolidate common libraries and runtime dependencies); runtime environment requirements (reduce variance, start from a common base); unnecessary components (for example debugging and troubleshooting tools); configuration and secret injection (the current system might not support a containerized environment); security requirements (a container security model might clash with a workload's need for super user privileges, direct access to system resources, or sole tenancy); deployment logic requirements (for example canary deployment, and whether the orchestration tool supports it).

#### Plan and build a foundation

- Provision and configure infrastructure to support workloads and to connect the source environment and Google Cloud. Tasks: 1. Build a resource hierarchy. 2. Configure IAM. 3. Set up billing. 4. Set up network connectivity. 5. Harden your security. 6. Set up logging, monitoring and alerting.
- Design a resource hierarchy that supports multiple environments (development, testing, production).
- Identities: for best isolation you need at least a service account for each deployment process step (for example artifact production and artifact storage need at least two). A distinct set of service accounts per environment makes environments independent; it increases complexity and operations burden but allows independent testing and validation of changes to deployment processes.
- Container infrastructure: a registry such as Artifact Registry, set up in a dedicated project to isolate it and its maintenance tasks; Kubernetes clusters (for example GKE); persistent storage for stateful workloads. With orchestration tools you needn't provision infrastructure per new workload (for example Autopilot automatically manages GKE cluster configuration).

#### Deploy your artifacts with container orchestration tools

- Containerize workloads and implement deployment processes. Containerizing is nontrivial; cover your own needs such as networking and traffic management, persistent storage, secret and configuration injection, and fault tolerance. The page covers building base container images and workload images.
- Automate artifact production, triggered each time source code is modified. Per image: 1. Build the image. 2. Run the test suite. 3. Store the image in a registry. For example Cloud Build builds artifacts, runs tests and stores results in Artifact Registry.
- Label every image: for example semantic versioning tags for releases; for unreleased images an identifier tied to the codebase point (for example the Git commit hash).
- Build a set of base images and a set of workload images; keep base images tightly controlled and supported to avoid proliferating unsupported runtime environments. Extend test suites to cover the images, not only the workloads (tools like InSpec run compliance tests against runtime environments).
- Implement deployment processes with orchestration tools (for example Cloud Deploy). Consider injecting configuration files and secrets and managing data for stateful workloads; configuration and secret injection are instrumental to produce immutable artifacts, which you can promote from development to quality assurance to production, lowering production risk because the same artifact passed multiple validations.
- Stateful workload storage options: persistent disks managed with GKE; fully managed databases (Cloud SQL, Firestore, Spanner); Filestore; Cloud Storage.

#### Optimize your environment

Requirements for this iteration: extend your monitoring system (new artifact production, deployment processes, runtime environments); extend test coverage (expand beyond the minimum end-to-end coverage); increase security (Binary Authorization to allow only signed images in clusters; Artifact Analysis to scan images in Artifact Registry for vulnerabilities).

### Step 2: Migrate to deployment automation

#### Assess and discover your workloads

- Manual approval steps: if needed, automate each step and place manual approval gates where appropriate.
- Deployment-per-time units: multiple deployments per day or hour is more complex than a few per month or year, but infrequent deployments reduce agility; set expectations and goals first.
- Factors that cause a new deployment: which external systems interact with deployment processes (for example deploy each release to development, but to quality assurance only if it meets quality criteria).

#### Plan and build a foundation

- Set up infrastructure for deployment processes per runtime environment. Per-environment infrastructure (development, QA, pre-production, production) gives flexibility to test process changes; a single infrastructure is simpler to manage but less flexible.
- Isolate environments and workloads with dedicated service accounts that don't share responsibilities; for example, don't reuse service accounts across runtime environments.

#### Deploy your artifacts with fully automated processes

- No manual interventions other than approval steps; use tools like Cloud Deploy.
- Each deployment process per artifact: 1. Deploy the artifact in the target runtime environment. 2. Inject configuration files and secrets. 3. Run the compliance test suite against the newly deployed artifact. 4. Promote the artifact to the production environment.
- Provide interfaces to trigger new deployments per your requirements.
- Code review is necessary because of the short feedback loop: deploying to production without review impacts stability and reliability; "An unreviewed, malformed, or malicious change might cause a service outage."

#### Optimize your environment

Requirements: extend monitoring to cover the infrastructure supporting automated deployment (find bottlenecks and unauthorized or accidental accesses and exploits; alerts when resource consumption reaches a threshold); implement more advanced deployment patterns (for example blue/green deployments); implement a break glass process.

## Options / Props

| Step | Assess | Foundation | Deploy | Optimize |
|---|---|---|---|---|
| 1. Container orchestration tools | Artifact inventory, test coverage, versions, branching, containerization fit | Resource hierarchy, service account per step, Artifact Registry, GKE / Kubernetes, persistent storage | Containerize; Cloud Build to Artifact Registry; Cloud Deploy | Monitoring, test coverage, Binary Authorization, Artifact Analysis |
| 2. Deployment automation | Manual approvals, deployments per time unit, deployment triggers | Per-environment infrastructure and dedicated service accounts | Automated pipeline with compliance tests and promotion; Cloud Deploy | Monitoring, advanced patterns (blue/green), break glass process |

## Notes

- The table in Options / Props summarizes the source's prose; the source has no such table.
- Product setup belongs to `gcp-devops` (Cloud Build, Artifact Registry, Cloud Deploy), `gcp-gke`, `gcp-security` (Binary Authorization) and `gcp-foundation` (hierarchy, IAM).
- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-automated-containerized-deployments (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploying-your-workloads.md](./deploying-your-workloads.md)
- [optimizing-your-environment.md](./optimizing-your-environment.md)
