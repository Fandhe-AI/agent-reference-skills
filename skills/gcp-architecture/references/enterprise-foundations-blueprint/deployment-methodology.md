---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/deployment-methodology
---

# Enterprise Foundations Blueprint: Deployment Methodology

"We recommend that you use declarative infrastructure to deploy your foundation in a consistent and controllable manner." The blueprint is deployed with a GitOps flow: Terraform defines infrastructure as code (IaC), a Git repository provides version control and approval of code, and Cloud Build provides CI/CD automation in the deployment pipeline.

## Signature / Usage

### Pipeline layers

To separate the teams and technology stack responsible for each layer, use different pipelines and different personas per layer:

- **Foundation pipeline**: deploys the foundation resources used across the platform. A single central team should manage the foundation resources consumed by multiple business units and workloads.
- **Infrastructure pipeline**: deploys projects and infrastructure used by workloads, such as VM instances or databases. The blueprint sets up a separate infrastructure pipeline for each business unit, or you might prefer a single infrastructure pipeline used by multiple teams.
- **Application pipeline**: deploys the artifacts for each workload, such as containers or images, to the infrastructure deployed by the infrastructure pipeline. You might have many different application teams with individual application pipelines.

### The foundation pipeline

- Deploys the foundation resources and sets up the infrastructure pipeline.
- To create it, first clone or fork `terraform-example-foundation` to your own Git repository and follow the `0-bootstrap` README. Review the README of each stage and implement stages sequentially.
- In `0-bootstrap`, the CICD project contains the Cloud Build foundation pipeline; the `seed` project includes the Cloud Storage buckets with the Terraform state (protected through Object Versioning) and the highly privileged service accounts the pipeline uses to create resources. When the CI/CD pipeline runs, it acts as the service accounts managed in the `seed` project.

### The infrastructure pipeline

- The foundation pipeline deploys multiple infrastructure pipelines. This separates platform-wide resources from workload-specific resources.
- In `terraform-example-foundation`, stage 4 configures an infrastructure pipeline and stage 5 demonstrates an example of using that pipeline to deploy infrastructure resources.
- Each infrastructure pipeline manages infrastructure independently of the foundation resources. Each business unit has its own pipeline, managed in a dedicated project in the `common` folder.
- Each has a service account with permission to deploy resources only to the projects of that business unit, creating a separation of duties between the privileged foundation-pipeline service accounts and those of each infrastructure pipeline.
- Multiple infrastructure pipelines are recommended "when you have multiple entities inside your organization that have the skills and appetite to manage their infrastructure separately, particularly if they have different requirements such as the types of pipeline validation policy they want to enforce". Alternatively, a single pipeline managed by a single team with consistent validation policies.

### The application pipeline

- Responsible for deploying application artifacts for each individual workload, such as images or Kubernetes containers that run the business logic of your application, to infrastructure resources deployed by your infrastructure pipeline.
- The enterprise foundation blueprint sets up the foundation pipeline and infrastructure pipeline, but doesn't deploy an application pipeline; for an example see the enterprise application blueprint (https://docs.cloud.google.com/architecture/blueprints/enterprise-application-blueprint/architecture).

### Automating your pipeline with Cloud Build

The controls below are built into the foundation and infrastructure pipelines of `terraform-example-foundation`. "If you are developing your own pipelines using other CI/CD automation tools, we recommend that you apply similar controls." (See the controls table.)

### Branching strategy

- Recommended: a persistent branch strategy for submitting code and deploying through the foundation pipeline. Three persistent branches (development, non-production, production) reflect the corresponding environments; ephemeral feature branches don't correspond to deployed resources.
- Enforce a pull request (PR) process so any code merged to a persistent branch has an approved PR.
- Steps:
  1. Create a new branch off the development branch for new capabilities or a bug fix, named with the type of change, a ticket number or other identifier, and a human-readable description, like `feature/123456-org-policies`.
  2. When complete, open a PR targeting the development branch.
  3. Submitting the PR triggers the foundation pipeline to run `terraform plan` and `terraform validate`.
  4. After validating, merge into the development branch.
  5. The merge triggers `terraform apply` to deploy the latest development changes to the development environment.
  6. Review changes in development using manual reviews, functional tests, or end-to-end tests; promote to non-production by opening a PR targeting the non-production branch and merging.
  7. For production, repeat step 6: review and validate, open a PR to the production branch, and merge.

## Options / Props

### Foundation pipeline stages (terraform-example-foundation)

| Stage | Description |
|---|---|
| `0-bootstrap` | Bootstraps a Google Cloud organization. This step also configures a CI/CD pipeline for the blueprint code in subsequent stages. - The **CICD project** contains the Cloud Build foundation pipeline for deploying resources. - The **`seed` project** includes the Cloud Storage buckets that contain the Terraform state of the foundation infrastructure and includes highly privileged service accounts that are used by the foundation pipeline to create resources. The Terraform state is protected through storage Object Versioning. When the CI/CD pipeline runs, it acts as the service accounts that are managed in the `seed` project. |

| Stage | Description |
|---|---|
| `1-org` | Sets up top-level shared folders, projects for shared services, organization-level logging, and baseline security settings through organization policies. |
| `2-environments` | Sets up development, non-production, and production environments within the Google Cloud organization that you've created. |
| `3-networks-dual-svpc` or `3-networks-hub-and-spoke` | Sets up shared VPCs in your chosen topology and the associated network resources. |

### Infrastructure pipeline stages

| Stage | Description |
|---|---|
| `4-projects` | Sets up a folder structure, projects, and an infrastructure pipeline. |
| `5-app-infra` (optional) | Deploys workload projects with a Compute Engine instance using the infrastructure pipeline as an example. |

### Cloud Build pipeline controls

| Control | Description |
|---|---|
| Separate build configurations to validate code before deploying | The blueprint uses two Cloud Build build configuration files for the entire pipeline, and each repository that is associated with a stage has two Cloud Build triggers that are associated with those build configuration files. When code is pushed to a repository branch, the build configuration files are triggered to first run `cloudbuild-tf-plan.yaml` which validates your code with policy checks and Terraform plan against that branch, then `cloudbuild-tf-apply.yaml` runs `terraform apply` on the outcome of that plan. |
| Terraform policy checks | The blueprint includes a set of Open Policy Agent constraints that are enforced by the policy validation in Google Cloud CLI. These constraints define the acceptable resource configurations that can be deployed by your pipeline. If a build doesn't meet policy in the first build configuration, then the second build configuration doesn't deploy any resources. The policies enforced in the blueprint are forked from `GoogleCloudPlatform/policy-library` on GitHub. You can write additional policies for the library to enforce custom policies to meet your requirements. |
| Principle of least privilege | The foundation pipeline has a different service account for each stage with an allow policy that grants only the minimum IAM roles for that stage. Each Cloud Build trigger runs as the specific service account for that stage. Using different accounts helps mitigate the risk that modifying one repository could impact the resources that are managed by another repository. To understand the particular IAM roles applied to each service account, see the `sa.tf` Terraform code in the bootstrap stage. |
| Cloud Build private pools | The blueprint uses Cloud Build private pools. Private pools let you optionally enforce additional controls such as restricting access to public repositories or running Cloud Build inside a VPC Service Controls perimeter. |
| Cloud Build custom builders | The blueprint creates its own custom builder to run Terraform. For more information, see `0-bootstrap/Dockerfile`. This control enforces that the pipeline consistently runs with a known set of libraries at pinned versions. |
| Deployment approval | Optionally, you can add a manual approval stage to Cloud Build. This approval adds an additional checkpoint after the build is triggered but before it runs so that a privileged user can manually approve the build. |

## Notes

- Terraform, Cloud Build, and Infrastructure Manager how-to belongs to the `gcp-iac` and `gcp-devops` skills.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/deployment-methodology (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [blueprint-summary.md](./blueprint-summary.md)
- [preventative-controls.md](./preventative-controls.md)
- [operation-best-practices-governance.md](./operation-best-practices-governance.md)
