---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-optimizing-your-environment
---

# Migrate to Google Cloud: Optimize your environment (optimize and tune the loop)

The optimize step (measure, analyze, optimize teams and environment, measure again) and the tuning of the optimization loop (codify, automate, monitor), from the optimization phase of the migration framework.

## Signature / Usage

### Optimize your environment and your teams

Activities: 1. Measure your environment, teams and optimization loop. 2. Analyze the data. 3. Perform the optimization activities. 4. Measure and analyze again.

#### Measure your environment, teams, and optimization loop

- Extend monitoring to gather data about environment, teams and the loop to establish a baseline. After requirements and goals are set you know which metrics are relevant (for example, SLOs and SLIs to reduce response latency need that metric gathered; likewise for SLOs on iteration duration).
- Gathering data might affect performance; evaluate the metrics and their sample intervals (a metric with a high sample frequency might degrade performance).
- On Google Cloud: Cloud Monitoring for metrics; Cloud Client Libraries for Cloud Monitoring or OpenTelemetry for custom metrics in workloads; GKE usage metering for CPU, GPU and TPU usage divided by namespace or label.
- Use the Cloud Architecture Center and Google Cloud Whitepapers as starting points for skills your teams may need.

#### Analyze data

Evaluate your environment against: SLOs; industry best practices; an environment without any technical debt.

- SLOs: if not met, enhance your teams or the loop (for example a latency SLO at a percentile that isn't met signals that part of the workload needs optimizing).
- Industry best practices: for example the Google Cloud setup checklist for a production-ready enterprise environment.
- Cost: export Cloud Billing data to BigQuery and analyze it with Data Studio to see resource usage and spending patterns.
- Technical debt: for example an SLO on resources monitored versus resources provisioned since the last iteration; if monitoring wasn't extended to new resources, technical debt increased. Consider the factors behind changes (a business need might require an increase, or it might be unexpected); they inform future targets.
- Google Cloud tools: Monitoring charts, dashboards and alerts; route Cloud Logging data for in-depth analysis and longer retention (aggregated sinks with Cloud Storage, Pub/Sub or BigQuery destinations); visualize BigQuery exports with Data Studio; use Recommender and Security Command Center to analyze the environment and processes for optimization targets.

After analysis answer two questions: 1. Are you meeting your optimization goals? If yes, the iteration is complete and you can start a new one. 2. Given the budgeted resources (time, money, expertise), can you achieve the goals set for this iteration? If yes, continue; otherwise refine goals to the resources available (for example schedule some goals for the next iteration if constrained by a fixed schedule).

#### Optimize your teams

- Design and implement a training program (or choose one prepared by professional Google Cloud trainers; see the assess-and-discover document's section on educating your organization).
- Optimize team structure and culture. Transformational leadership is a starting point for frameworks to execute and measure organizational change toward DevOps practices; for practical guidance see the Site Reliability Engineering book and the Site Reliability Workbook.

#### Optimize your environment

General techniques (you can also do activities specific to your infrastructure and services):

- Codify everything: use Cloud APIs and your choice of tools and version control for Infrastructure as Code (IaC). Terraform can provision Google Cloud resources; Ansible, Chef or Puppet can configure them. IaC helps implement a rollback strategy (revert changes to the code) and avoid unexpected failures by testing changes. Apply similar processes to policies as code (Open Policy Agent) and operations as code (GitOps). Adopt IaC early and gradually to evaluate suitability.
- Automate everything: eliminate toil by increasing automation (per SRE). Not all automation requires highly specialized skills; a short script run periodically can save hours. Tools: Google Cloud CLI, Cloud APIs, Cloud Scheduler, Managed Service for Apache Airflow, Cloud Run.
- Monitor everything: without detailed measures you can't improve. Monitor all essential metrics for your goals; "plan to monitor the four golden signals at minimum." Monitoring and Logging are managed services. You might need a monitoring system that can monitor hybrid and multicloud environments to satisfy data restriction policies that force data to certain physical locations, or services spanning clouds.
- Adopt a cloud-ready approach: CNCF defines a cloud-native application as scalable, resilient, manageable and observable by technologies such as containers, service meshes, microservices, immutable infrastructure and declarative APIs. Managed services: GKE, Cloud Run, Cloud Service Mesh, Logging, Monitoring.
- Cost management: billing and cost models differ from on-premises; see "Migrate to Google Cloud: Minimize costs".

#### Measure and analyze again

Did you meet your optimization goals? If yes, move on; if no, return to the beginning of the optimize-your-environment-and-teams phase.

### Tune the optimization loop

- Codify the optimization loop: document and define it in a standardized, manageable form. You can use a fully managed service such as Managed Airflow to create, schedule, monitor and manage workflows; or represent processes with BPMN and then codify with a standardized language such as BPEL. With IaC, describing processes in code lets you manage them like the rest of the environment.
- Automate the optimization loop: automate tasks where no human decision is required (measuring data, producing aggregate reports), for example automate analysis with Cloud Monitoring to check SLOs. Even small automations can significantly increase efficiency.
- Monitor the optimization loop: track how much time and how many resources teams spent on each step; for example use an issue tracking system and a project management tool for metrics like issue resolution time and time to completion.

## Options / Props

| Technique | Google Cloud products / tools named |
|---|---|
| Measure | Cloud Monitoring; Cloud Client Libraries for Cloud Monitoring; OpenTelemetry; GKE usage metering |
| Analyze | Monitoring charts / dashboards / alerts; Cloud Logging aggregated sinks (Cloud Storage, Pub/Sub, BigQuery); Cloud Billing export to BigQuery; Data Studio; Recommender; Security Command Center |
| Codify everything | Cloud APIs; Terraform; Ansible, Chef, Puppet; Open Policy Agent; GitOps |
| Automate everything | Google Cloud CLI; Cloud APIs; Cloud Scheduler; Managed Service for Apache Airflow; Cloud Run |
| Monitor everything | Monitoring; Logging (four golden signals at minimum) |
| Cloud-ready | GKE; Cloud Run; Cloud Service Mesh; Logging; Monitoring |
| Codify the loop | Managed Airflow; BPMN; BPEL |

## Notes

- The table in Options / Props summarizes the source's prose; the source has no such table.
- Managed Service for Apache Airflow (formerly Cloud Composer) belongs to `gcp-data-pipelines`.
- Product setup belongs to `gcp-observability`, `gcp-iac`, `gcp-bigquery`, `gcp-security-compliance` (Security Command Center), `gcp-gke`, `gcp-run` and `gcp-data-pipelines` (Managed Service for Apache Airflow).
- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-optimizing-your-environment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [optimizing-your-environment.md](./optimizing-your-environment.md)
- [automated-containerized-deployments.md](./automated-containerized-deployments.md)
