---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control
---

# Access control with IAM for Agent Platform

Agent Platform uses IAM to manage access to resources. Access can be granted at the project level or, for a few resource types, at the resource level. Predefined roles, custom roles (recommended for least privilege) and basic roles are available. Agent Platform resources act through Google-managed service agents, which need additional grants for data in other projects. Access to Agent Platform Workbench instances is covered on a separate page.

## Signature / Usage

### Create the Agent Platform service agents

The source names `gcloud beta services identity create` without showing the command; the command below is borrowed. The response shows only the primary service agent, so check the IAM page for the Custom Code Service Agent (Notes).

```bash
gcloud beta services identity create --service=aiplatform.googleapis.com --project=PROJECT-ID-OR-PROJECT-NUMBER
```

## Options / Props

### Predefined roles (permission lists omitted)

| Role | Role ID | Description |
|---|---|---|
| Agent Platform Administrator | `roles/aiplatform.admin` | Grants full access to all resources in Agent Platform. |
| Aiplatform Editor | `roles/aiplatform.editor` | Editor role for aiplatform |
| Agent Platform Express User ^Beta^ | `roles/aiplatform.expressUser` | Grants user access to Agent Platform Express. |
| Agent Platform User | `roles/aiplatform.user` | Grants access to use all resource in Agent Platform. |
| Agent Platform Viewer | `roles/aiplatform.viewer` | Grants access to view all resource in Agent Platform. |
| Agent Platform Agents Admin Role ^Beta^ | `roles/aiplatform.agentsAdmin` | Grants full administrative access to Agent Platform agents and collaborative projects, including reading and managing their memories and their access control policies. |
| Agent Platform Agents Creator Role ^Beta^ | `roles/aiplatform.agentsCreator` | Grants access to create and discover Agent Platform agents and their auth providers, and to create and list collaborative projects. |
| Agent Platform Agents User Role ^Beta^ | `roles/aiplatform.agentsUser` | Grants access to view agents and to create, update, cancel, and delete their tasks, and to work in collaborative projects and their memories. |
| Agent Platform Agents Viewer Role ^Beta^ | `roles/aiplatform.agentsViewer` | Grants read-only access to Agent Platform agents and collaborative projects, including project memories. |
| Colab Enterprise Admin | `roles/aiplatform.colabEnterpriseAdmin` | Admin role of using colab enterprise. |
| Colab Enterprise User | `roles/aiplatform.colabEnterpriseUser` | User role of using colab enterprise. |
| Agent Platform Feature Store EntityType owner | `roles/aiplatform.entityTypeOwner` | Provides full access to all permissions for a particular entity type resource. Lowest-level resources where you can grant this role: Entity type |
| Agent Platform Express Admin ^Beta^ | `roles/aiplatform.expressAdmin` | Grants admin access to Agent Platform Express. |
| Agent Platform Feature Store Admin | `roles/aiplatform.featurestoreAdmin` | Grants full access to all resources in Agent Platform Feature Store. Lowest-level resources where you can grant this role: Entity type |
| Agent Platform Feature Store Data Viewer | `roles/aiplatform.featurestoreDataViewer` | This role provides permissions to read Feature data. Lowest-level resources where you can grant this role: Entity type |
| Agent Platform Feature Store Data Writer | `roles/aiplatform.featurestoreDataWriter` | This role provides permissions to read and write Feature data. Lowest-level resources where you can grant this role: Entity type |
| Agent Platform Feature Store Instance Creator | `roles/aiplatform.featurestoreInstanceCreator` | Administrator of Featurestore resources, but not the child resources under Featurestores. Lowest-level resources where you can grant this role: Featurestore |
| Agent Platform Feature Store Resource Viewer | `roles/aiplatform.featurestoreResourceViewer` | Viewer of all resources in Agent Platform Feature Store but cannot make changes. Lowest-level resources where you can grant this role: Entity type |
| Agent Platform Feature Store User ^Beta^ | `roles/aiplatform.featurestoreUser` | Deprecated. Use featurestoreAdmin instead. |
| Agent Platform Memory Bank Editor Role | `roles/aiplatform.memoryEditor` | Grants edit access to Agent Platform Memory Bank. |
| Agent Platform Memory Bank User Role | `roles/aiplatform.memoryUser` | Grants full user access to Agent Platform Memory Bank. |
| Agent Platform Memory Bank Viewer Role | `roles/aiplatform.memoryViewer` | Grants viewer access to Agent Platform Memory Bank. |
| Agent Platform Migration Service User | `roles/aiplatform.migrator` | Grants access to use migration service in Agent Platform |
| Notebook Executor User ^Beta^ | `roles/aiplatform.notebookExecutorUser` | Grants users full access to schedules and notebook execution jobs. |
| Notebook Runtime Admin | `roles/aiplatform.notebookRuntimeAdmin` | Grants full access to all runtime templates and runtimes in Notebook Service. |
| Notebook Runtime User | `roles/aiplatform.notebookRuntimeUser` | Grants users permissions to create runtime resources using a runtime template and manage the runtime resources they created. |
| Vertex AI Platform Provisioned Throughput Admin ^Beta^ | `roles/aiplatform.provisionedThroughputAdmin` | Grants access to use all resources related to Vertex AI Provisioned Throughput |
| Vertex AI Platform Publisher Provisioned Throughput Admin ^Beta^ | `roles/aiplatform.publisherProvisionedThroughputAdmin` | Grants Publisher access to use all resources related to Vertex AI Provisioned Throughput Orders |
| Vertex AI Platform Publisher Provisioned Throughput Viewer ^Beta^ | `roles/aiplatform.publisherProvisionedThroughputViewer` | Grants Publisher access to view all resources related to Vertex AI Provisioned Throughput Orders |
| Agent Platform Sessions Editor Role | `roles/aiplatform.sessionEditor` | Grants edit access to Agent Platform Sessions. |
| Agent Platform Sessions User Role | `roles/aiplatform.sessionUser` | Grants full user access to Agent Platform Sessions. |
| Agent Platform Sessions Viewer Role | `roles/aiplatform.sessionViewer` | Grants viewer access to Agent Platform Sessions |
| Agent Platform Tensorboard Web App User ^Beta^ | `roles/aiplatform.tensorboardWebAppUser` | Grants access to the Vertex AI TensorBoard web app. |

### Service agent roles (grant only to service agents)

| Role | Role ID | Description |
|---|---|---|
| Vertex AI Agent Sandbox Service Agent | `roles/aiplatform.agentSandboxServiceAgent` | Vertex AI Service Agent used to access Agent Sandbox managed resources in consumer project with restricted permissions. |
| Vertex AI Batch Prediction Service Agent | `roles/aiplatform.batchPredictionServiceAgent` | Vertex AI Batch Prediction Service Agent for serving batch prediction requests. |
| Vertex AI Colab Service Agent | `roles/aiplatform.colabServiceAgent` | Gives Vertex AI Colab the proper permissions to function. |
| Vertex AI Custom Code Service Agent | `roles/aiplatform.customCodeServiceAgent` | Gives Vertex AI Custom Code the proper permissions. The aiplatform.customJobs.create IAM permission is highly privileged. Through Vertex AI Custom Training jobs, it effectively grants editor-level access to other services activated for the consumer project, such as GCS and BigQuery. |
| Vertex AI Extension Custom Code Service Agent | `roles/aiplatform.extensionCustomCodeServiceAgent` | Gives Vertex AI Extension that executes custom code the permissions it needs to function. |
| Vertex AI Extension Service Agent | `roles/aiplatform.extensionServiceAgent` | Gives Vertex AI Extension the permissions it needs to function. |
| Vertex AI Model Monitoring Service Agent | `roles/aiplatform.modelMonitoringServiceAgent` | Gives Vertex AI Model Monitoring the permissions it needs to function. |
| Vertex AI Notebook Service Agent | `roles/aiplatform.notebookServiceAgent` | Vertex AI Service Agent used to run Notebook managed resources in user project with restricted permissions. |
| Vertex AI Online Prediction Service Agent | `roles/aiplatform.onlinePredictionServiceAgent` | Gives Vertex AI Online Prediction the permissions it needs to function. |
| Vertex AI RAG Data Service Agent | `roles/aiplatform.ragServiceAgent` | Vertex AI Service Agent used by Vertex RAG to access user imported data, Vertex AI, Document AI processors, and Vector Search in the project |
| Vertex AI Rapid Eval Service Agent | `roles/aiplatform.rapidevalServiceAgent` | Vertex AI Service Agent used by GenAI Rapid Evaluation Service to access publisher model endpoints in the user project |
| Vertex AI Reasoning Engine Service Agent | `roles/aiplatform.reasoningEngineServiceAgent` | Gives Vertex AI Reasoning Engine the proper permissions to function. The aiplatform.reasoningEngines.create IAM permission implies read access to the GCS objects of the consumer project through this service agent. |
| Vertex AI Service Agent | `roles/aiplatform.serviceAgent` | Gives Vertex AI the permissions it needs to function. |
| Vertex AI Telemetry Service Agent | `roles/aiplatform.telemetryServiceAgent` | Allows Vertex AI Telemetry Service Agent to access telemetry data. |
| Vertex AI Tuning Service Agent | `roles/aiplatform.tuningServiceAgent` | Vertex AI Service Agent used for tuning in user project. |

### Agent Platform service agents

| Name | Used for | Email address | Role |
|---|---|---|---|
| Agent Platform Service Agent | Agent Platform capabilities | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | [`roles/aiplatform.serviceAgent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#aiplatform.serviceAgent) |
| Gemini Enterprise Agent Platform RAG Data Service Agent | Agent Platform RAG accesses user-imported data, Agent Platform, Document AI processors in the project | `service-PROJECT_NUMBER@gcp-sa-vertex-rag.iam.gserviceaccount.com` | [`roles/aiplatform.ragServiceAgent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#aiplatform.ragServiceAgent) |
| Gemini Enterprise Agent Platform Custom Code Service Agent | Custom training code Ray on Agent Platform application code | `service-PROJECT_NUMBER@gcp-sa-aiplatform-cc.iam.gserviceaccount.com` | [`roles/aiplatform.customCodeServiceAgent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#aiplatform.customCodeServiceAgent) |
| Agent Platform Extension Service Agent | Vertex Extensions | `service-PROJECT_NUMBER@gcp-sa-vertex-ex.iam.gserviceaccount.com` | `roles/aiplatform.extensionServiceAgent` |
| Cloud AI Platform Notebooks Service Account | Agent Platform Workbench capabilities | `service-PROJECT_NUMBER@gcp-sa-notebooks.iam.gserviceaccount.com` | [`roles/notebooks.serviceAgent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#notebooks.serviceAgent) |

### Additional roles for BigQuery tables in a different project

| Table type | Table project | Data source project | Role addition required |
|---|---|---|---|
| [Native BigQuery table](https://docs.cloud.google.com/bigquery/docs/tables-intro) | Home project | N/A | None. |
| [Native BigQuery table](https://docs.cloud.google.com/bigquery/docs/tables-intro) | Different project | N/A | `BigQuery Data Viewer` for different project. [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project). |
| [BigQuery view](https://docs.cloud.google.com/bigquery/docs/views) | Home project | N/A | None. |
| [BigQuery view](https://docs.cloud.google.com/bigquery/docs/views) | Different project | N/A | `BigQuery Data Viewer` for different project. [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project). |
| [External BigQuery data source backed by Bigtable](https://docs.cloud.google.com/bigquery/external-data-bigtable) | Home project | Home project | `Bigtable Reader` for home project. [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#home-project). |
| [External BigQuery data source backed by Bigtable](https://docs.cloud.google.com/bigquery/external-data-bigtable) | Home project | Different project | `Bigtable Reader` for different project. [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project). |
| [External BigQuery data source backed by Bigtable](https://docs.cloud.google.com/bigquery/external-data-bigtable) | Different project | Different project | `Bigtable Reader` for different project, and a BigQuery role (source says `BigQuery Reader`; the IAM roles reference lists no role of that name, so confirm the role on the official page). [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project). |
| [External BigQuery data source backed by Cloud Storage](https://docs.cloud.google.com/bigquery/external-data-cloud-storage) | Home project | Home project | None. |
| [External BigQuery data source backed by Cloud Storage](https://docs.cloud.google.com/bigquery/external-data-cloud-storage) | Home project | Different project | `Storage Object Viewer` for different project. [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project). |
| [External BigQuery data source backed by Cloud Storage](https://docs.cloud.google.com/bigquery/external-data-cloud-storage) | Different project | Different project | `Storage Object Viewer` and `BigQuery Data Viewer` for different project. [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project). |
| [External BigQuery data source backed by Google Sheets](https://docs.cloud.google.com/bigquery/external-data-drive) | Home project | N/A | Share your Sheets file with the Agent Platform service account. [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#share-sheets). |
| [External BigQuery data source backed by Sheets](https://docs.cloud.google.com/bigquery/external-data-drive) | Different project | N/A | [A BigQuery role for different project](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project) (source says `BigQuery Reader`; the IAM roles reference lists no role of that name, so confirm the role on the official page) and [share your Sheets file with the Agent Platform service account](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#share-sheets). |

## Notes

- Service agent roles: Each description in the source ends with: "Do not grant service agent roles to any principals except service agents."
- Additional roles for BigQuery tables in a different project: The term "home project" refers to the project where the Agent Platform dataset or model is located; "different project" refers to any other project.
- Breaking change (2026-12-07 release note): `roles/aiplatform.user`, `roles/aiplatform.editor`, `roles/aiplatform.viewer`, `roles/aiplatform.expressUser` and `roles/aiplatform.expressAdmin` no longer include, where they previously did, the Memory Bank permissions (`aiplatform.memories.*`, `aiplatform.memoryRevisions.*`) or the Sessions permissions (`aiplatform.sessions.create`, `delete`, `get`, `list` and `update`, and `aiplatform.sessionEvents.append` and `list`). The release note doesn't list `aiplatform.sessions.run`. `roles/aiplatform.admin` keeps them, and agents on Agent Runtime that use Agent Identity or the default service agent aren't affected. User accounts and custom service accounts need the dedicated `memoryUser` / `memoryEditor` / `memoryViewer` and `sessionUser` / `sessionEditor` / `sessionViewer` roles above, or a custom role. Source inconsistency: the permission lists on the access control page (retrieved 2026-12-24) still show the permissions that each of the five roles previously included; follow the release note, and check a role with `gcloud iam roles describe`.
- Custom roles are recommended: "Predefined roles often contain more permissions than you need." Example from the source: a custom role with only `aiplatform.endpoints.predict`, assigned to a service account on an endpoint, lets it call the endpoint for predictions but not control the endpoint.
- Granting `aiplatform.endpoints.deploy` in a custom role might allow a user to export other deployed or deployable models from the project; to allow deploying specific models but not others, the source recommends separate projects.
- Basic roles (Owner, Editor, Viewer) caution: "Basic roles include thousands of permissions across all Google Cloud services. In production environments, don't grant basic roles unless there is no alternative." `roles/aiplatform.admin` grants full access to all Agent Platform resources.
- Project-level versus resource-level: for most Agent Platform resources access is controlled only by project, folder and organization. Resource-level policies are supported for specific types such as a featurestore, entity type and Model Registry (Model Registry access is managed at the Agent Platform level). Users share control of all resources they can access: if a user registers a model, all other authorized users in the project can access, change and delete it. Resource-level policies do not affect project-level policies; a resource inherits all policies from its ancestry. Access changes take time to propagate.
- Resources act with their own identity (by default an Agent Platform service agent attached to the project where the resource is created), distinct from the principal that created them. Do not remove default roles and permissions of service agents unless you are sure they are unnecessary.
- Source inconsistency: the source says that the Custom Code Service Agent "is created only if you run custom training code to train a custom-trained model", and that `gcloud beta services identity create` "creates the primary service agent and the custom code service agent. However, only the primary service agent is returned in the response." Not in the official docs: rely on it only after you see it on the IAM page (below).
- To obtain an OAuth 2.0 token with the `https://www.googleapis.com/auth/cloud-platform` scope in custom training code, use a custom service account; the Custom Code Service Agent cannot be given that access.
- Cloud Storage in a different project: give the Agent Platform service agent `Storage > Storage Object Viewer` there; for uploads to a bucket in a different project for an import operation, `Storage > Storage Object Creator`.
- The Agent Platform service agent is created automatically after the first asynchronous job (for example, creating an endpoint), or explicitly with `gcloud beta services identity create`. In the Console IAM page, select **Include Google-provided role grants**; the source's filter `Principal:@gcp-sa-aiplatform-cc.iam.gserviceaccount.com` finds the Custom Code Service Agent, and the primary agent is `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` (`Principal:@gcp-sa-aiplatform.iam.gserviceaccount.com`; not in the official docs).
- Sheets-backed tables: share the sheet with the account named `Agent Platform Service Agent`.
- Source inconsistency: the source's table names `BigQuery Reader` in the two rows marked above and `BigQuery Data Viewer` in others; the IAM roles page for BigQuery lists no role named `BigQuery Reader` (https://docs.cloud.google.com/iam/docs/roles-permissions/bigquery, retrieved 2026-11-14).
- Service agents are named in the source with the older Vertex AI names for several roles; the role IDs keep the `aiplatform` prefix.
- The service agents and BigQuery tables are copied from the source, including links, apart from the two marked cells. The predefined-role and service-agent-role tables are rebuilt from the source's two-column (`Role` / `Permissions`) tables: the role name, role ID and description are taken from each `Role` cell, and permission lists for each role are omitted here; the source lists the full permissions per role (for example `roles/aiplatform.viewer` and the service agents). See https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform. The source also describes Console steps and a Workbench instances page.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup (its note says the response might display only the Vertex AI Service Agent although the Reasoning Engine Service Agent is also created).
- General IAM, service accounts and Organization Policy are covered by the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control (retrieved 2026-11-21; predefined role descriptions and permission lists of the broad roles rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes (2026-12-07 entry, retrieved 2026-12-23; CC BY 4.0; Memory Bank and Sessions permissions)

## Related

- [cmek.md](./cmek.md)
- [vpc-service-controls.md](./vpc-service-controls.md)
- [audit-logging.md](./audit-logging.md)
