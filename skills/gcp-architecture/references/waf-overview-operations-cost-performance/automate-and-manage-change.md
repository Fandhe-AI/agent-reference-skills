---
source: https://docs.cloud.google.com/architecture/framework/operational-excellence/automate-and-manage-change
---

# Automate and manage change

This operational excellence principle covers infrastructure as code (IaC), standard operating procedures, a structured change management process, and automation and orchestration.

## Signature / Usage

### Principle overview

Effective change management and automation use strategies that minimize disruption and integrate changes seamlessly with existing systems. Foundational elements (represented by the processes, tooling, and governance focus areas of operational readiness):

- Change governance: clear policies and procedures for change management, including approval processes and communication plans.
- Risk assessment: identify potential risks of changes and mitigate them through risk management techniques.
- Testing and validation: thoroughly test changes to meet functional and performance requirements and mitigate regressions.
- Controlled deployment: implement changes in a controlled manner, with users seamlessly transitioned to the new environment and mechanisms to seamlessly roll back if needed.

### Adopt IaC

Focus areas: processes and tooling. Define and manage cloud infrastructure declaratively with tools like Terraform; benefits are consistency, repeatability, simplified change management, and faster, more reliable deployments.

- Human-readable resource configurations (for example JSON or YAML) that administrators and operators can understand, modify, and collaborate on.
- Consistency and repeatability: infrastructure is provisioned and configured the same way every time regardless of who deploys, reducing errors and keeping infrastructure in a known state.
- Accountability and simplified troubleshooting: with IaC in version control you can track changes, identify when and by whom changes were made, and roll back to previous versions.

### Implement version control

Focus areas: governance and tooling. A version control system like Git is a key component of the IaC process.

- Tracking changes to IaC code and configurations gives visibility into the evolution of code, makes it easier to understand the impact of changes, and fosters collaboration.
- Most version control systems let you roll back changes, which mitigates the risk of unintended consequences or errors.

### Build CI/CD pipelines

Focus area: tooling. CI/CD pipelines automate build, test, and deployment stages for faster and more frequent releases with improved quality control; continuous integration integrates code changes into a central repository (typically Git) and facilitates early detection and resolution of issues.

- Cloud Build: fully managed build service; build steps are defined declaratively; integrates with popular source-code management platforms and can be triggered by events such as code pushes and pull requests.
- Cloud Deploy: serverless deployment service that automates deployment to environments such as testing, staging, and production; provides blue-green deployments, traffic splitting, and rollback capabilities.
- Integrate pipelines with version control and testing frameworks; running automated tests in the pipeline lets teams find and fix issues before production.

### Use configuration management tools

Focus area: tooling. Tools like Puppet, Chef, Ansible, and VM Manager automate configuration and management of cloud resources and ensure resource consistency and compliance across environments.

- Significant reduction in the risk of manual errors: configurations are applied consistently and accurately.
- Improvement in operational efficiency: frees IT staff for strategic initiatives.
- Simplified management of complex cloud infrastructure: a centralized platform to track configurations, identify issues, and implement changes, improving visibility, control, and security.

### Automate testing

Focus areas: processes and tooling. Integrate automated testing into CI/CD pipelines to validate changes before deployment.

- Early detection of bugs and defects (avoiding costly rework later).
- High quality and standards-based code.
- Test types: unit testing (individual units such as functions or methods); integration testing (interactions between components or modules); end-to-end testing (simulates real-world scenarios to test the application as a whole; often used along with unit and integration testing).
- Choose appropriate testing tools and frameworks and establish a clear testing strategy that outlines the types of tests, frequency of testing, and criteria for passing or failing a test.

## Options / Props

| Recommendation | Focus areas | Tools / products named |
| --- | --- | --- |
| Adopt IaC | processes, tooling | Terraform |
| Implement version control | governance, tooling | Git |
| Build CI/CD pipelines | tooling | Cloud Build, Cloud Deploy |
| Use configuration management tools | tooling | Puppet, Chef, Ansible, VM Manager |
| Automate testing | processes, tooling | unit, integration, end-to-end tests |

## Notes

- Terraform and Infrastructure Manager belong to the `gcp-iac` skill; Cloud Build and Cloud Deploy to `gcp-devops`; VM Manager to `gcp-compute`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/operational-excellence/automate-and-manage-change (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [operational-excellence.md](./operational-excellence.md)
- [continuously-improve-and-innovate.md](./continuously-improve-and-innovate.md)
