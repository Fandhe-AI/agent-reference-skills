---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging
---

# Cloud Audit Logs for Agent Platform

Agent Platform writes Admin Activity, Data Access and System Event audit logs to Cloud Audit Logs under the service name `aiplatform.googleapis.com` with the resource type `audited_resource`. This page lists which API operations fall into each audit log category, the log names, which logs are enabled by default and how to read them.

## Signature / Usage

### Audit log names

```text
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Factivity
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Factivity
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Factivity
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Factivity
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fpolicy
```

### Read project-level audit logs with gcloud

Adapted (not in the official docs): added `protoPayload.serviceName="aiplatform.googleapis.com"`, so only Agent Platform entries are returned (Notes).

```bash
gcloud logging read 'logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com AND protoPayload.serviceName="aiplatform.googleapis.com"' \
    --project=PROJECT_ID
```

Folder, organization and billing account variants use `--folder=FOLDER_ID`, `--organization=ORGANIZATION_ID` and `--billing-account=BILLING_ACCOUNT_ID` with the matching `logName : folders/...`, `organizations/...` or `billingAccounts/...` prefix; keep the `protoPayload.serviceName` condition. Add `--freshness` to read logs older than 1 day.

### Read audit logs with the Logging API (`entries.list` request body)

Adapted (not in the official docs): added `protoPayload.serviceName="aiplatform.googleapis.com"`, so only Agent Platform entries are returned (Notes).

```json
{
  "resourceNames": [
    "projects/PROJECT_ID"
  ],
  "pageSize": 5,
  "filter": "logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com AND protoPayload.serviceName=\"aiplatform.googleapis.com\""
}
```

## Options / Props

### Audited operations

| Audit logs category | Agent Platform operations |
|---|---|
| Admin Activity audit logs | batchPredictionJobs.cancel batchPredictionJobs.create batchPredictionJobs.delete customJobs.cancel customJobs.create customJobs.delete dataLabelingJobs.cancel dataLabelingJobs.create dataLabelingJobs.delete datasets.create datasets.delete datasets.export datasets.import datasets.patch endpoints.create endpoints.delete endpoints.deployModel endpoints.patch endpoints.undeployModel featurestores.create featurestores.delete featurestores.patch featurestores.setIamPolicy featurestores.entityTypes.create featurestores.entityTypes.delete featurestores.entityTypes.patch featurestores.entityTypes.setIamPolicy featurestores.entityTypes.features.batchCreate featurestores.entityTypes.features.create featurestores.entityTypes.features.delete featurestores.entityTypes.features.patch hyperparameterTuningJobs.cancel hyperparameterTuningJobs.create hyperparameterTuningJobs.delete indexEndpoints.create indexEndpoints.delete indexEndpoints.deployIndex indexEndpoints.mutateDeployedIndex indexEndpoints.patch indexEndpoints.undeployIndex memories.create memories.delete memories.generate memories.purge memories.update memoryRevisions.rollback metadataStores.create metadataStores.delete metadataStores.artifacts.create metadataStores.artifacts.delete metadataStores.artifacts.patch metadataStores.artifacts.purge metadataStores.contexts.addContextArtifactsAndExecutions metadataStores.contexts.addContextChildren metadataStores.contexts.create metadataStores.contexts.delete metadataStores.contexts.patch metadataStores.contexts.purge metadataStores.executions.addExecutionEvents metadataStores.executions.create metadataStores.executions.delete metadataStores.executions.patch metadataStores.executions.purge metadataStores.metadataSchemas.create migratableResources.batchMigrate modelDeploymentMonitoringJobs.create modelDeploymentMonitoringJobs.delete modelDeploymentMonitoringJobs.patch modelDeploymentMonitoringJobs.pause modelDeploymentMonitoringJobs.resume modelDevelopmentClusters.create modelDevelopmentClusters.delete modelDevelopmentClusters.update models.delete models.deleteVersion models.export models.mergeVersionAliases models.patch models.upload models.evaluations.import models.evaluations.slices.batchImport modelMonitors.create modelMonitors.delete modelMonitors.update modelMonitoringJobs.create modelMonitoringJobs.delete operations.cancel pipelineJobs.cancel pipelineJobs.create pipelineJobs.delete ragCorpora.create ragCorpora.delete ragEngineConfigs.update sandboxEnvironments.create sandboxEnvironments.delete sandboxEnvironments.snapshot sandboxEnvironmentSnapshots.delete sandboxEnvironmentTemplates.create sandboxEnvironmentTemplates.delete schedules.create schedules.delete schedules.update specialistPools.create specialistPools.delete specialistPools.patch studies.create studies.delete studies.trials.addTrialMeasurement studies.trials.complete studies.trials.create studies.trials.delete studies.trials.stop studies.trials.suggest tensorboards.create tensorboards.delete tensorboards.patch tensorboards.experiments.create tensorboards.experiments.delete tensorboards.experiments.patch tensorboards.experiments.write tensorboards.experiments.runs.batchCreate tensorboards.experiments.runs.create tensorboards.experiments.runs.delete tensorboards.experiments.runs.patch tensorboards.experiments.runs.write tensorboards.experiments.runs.timeSeries.batchCreate tensorboards.experiments.runs.timeSeries.create tensorboards.experiments.runs.timeSeries.delete tensorboards.experiments.runs.timeSeries.patch trainingPipelines.cancel trainingPipelines.create trainingPipelines.delete tuningJobs.cancel tuningJobs.create deploymentResourcePool.create deploymentResourcePool.delete semanticGovernancePolicies.create semanticGovernancePolicies.update semanticGovernancePolicies.delete |
| Data Access (ADMIN_READ) audit logs | batchPredictionJobs.get batchPredictionJobs.list customJobs.get customJobs.list dataLabelingJobs.get dataLabelingJobs.list datasets.get datasets.list datasets.annotationSpecs.get datasets.annotations.list datasets.savedQueries.list endpoints.get endpoints.list featurestores.get featurestores.getIamPolicy featurestores.list featurestores.searchFeatures featurestores.entityTypes.get featurestores.entityTypes.getIamPolicy featurestores.entityTypes.list featurestores.entityTypes.features.get featurestores.entityTypes.features.list hyperparameterTuningJobs.get hyperparameterTuningJobs.list indexEndpoints.get indexEndpoints.list indexes.get memories.get memories.list memoryRevisions.get memoryRevisions.list metadataStores.get metadataStores.list metadataStores.artifacts.get metadataStores.artifacts.list metadataStores.artifacts.queryArtifactLineageSubgraph metadataStores.contexts.get metadataStores.contexts.list metadataStores.contexts.queryContextLineageSubgraph metadataStores.executions.get metadataStores.executions.list metadataStores.executions.queryExecutionInputsAndOutputs metadataStores.metadataSchemas.get metadataStores.metadataSchemas.list migratableResources.search modelDeploymentMonitoringJobs.get modelDeploymentMonitoringJobs.list models.get models.list models.listVersions models.evaluations.get models.evaluations.list models.evaluations.slices.get models.evaluations.slices.list modelMonitors.get modelMonitors.list modelMonitoringJobs.get modelMonitoringJobs.list pipelineJobs.get pipelineJobs.list ragCorpora.get ragCorpora.list ragEngineConfigs.get sandboxEnvironments.get sandboxEnvironments.list sandboxEnvironmentSnapshots.get sandboxEnvironmentSnapshots.list sandboxEnvironmentTemplates.get sandboxEnvironmentTemplates.list schedules.get schedules.list specialistPools.get specialistPools.list studies.get studies.list studies.lookup studies.trials.checkTrialEarlyStoppingState studies.trials.get studies.trials.list studies.trials.listOptimalTrials tensorboards.get tensorboards.list tensorboards.experiments.get tensorboards.experiments.list tensorboards.experiments.runs.get tensorboards.experiments.runs.list tensorboards.experiments.runs.timeSeries.batchRead tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries tensorboards.experiments.runs.timeSeries.get tensorboards.experiments.runs.timeSeries.list tensorboards.experiments.runs.timeSeries.read tensorboards.experiments.runs.timeSeries.readBlobData trainingPipelines.get trainingPipelines.list tuningJobs.get tuningJobs.list deploymentResourcePool.get deploymentResourcePool.list deploymentResourcePool.queryDeployedModels semanticGovernancePolicies.list semanticGovernancePolicies.get |
| Data Access (DATA_READ) audit logs | datasets.dataItems.list endpoints.chatCompletions endpoints.computeTokens endpoints.countTokens endpoints.directPredict endpoints.directRawPredict endpoints.explain endpoints.fetchPredictOperation endpoints.generateContent endpoints.invoke endpoints.predict endpoints.predictLongRunning endpoints.rawPredict endpoints.serverStreamingPredict endpoints.streamDirectPredict endpoints.streamDirectRawPredict endpoints.streamGenerateContent endpoints.streamRawPredict featurestores.batchReadFeatureValues featurestores.entityTypes.exportFeatureValues featurestores.entityTypes.readFeatureValues featurestores.entityTypes.streamingReadFeatureValues indexEndpoints.findNeighbors memories.retrieve modelDeploymentMonitoringJobs.searchModelDeploymentMonitoringStatsAnomalies modelMonitors.searchModelMonitoringAlerts modelMonitors.searchModelMonitoringStats onlineEvaluators.get onlineEvaluators.list publishers.models.batchEmbedContents publishers.models.computeTokens publishers.models.countTokens publishers.models.embedContent publishers.models.fetchPredictOperation publishers.models.generateContent publishers.models.predict publishers.models.predictLongRunning publishers.models.rawPredict publishers.models.serverStreamingPredict publishers.models.streamGenerateContent publishers.models.streamRawPredict ragFiles.get ragFiles.list sessions.get sessions.list sessionEvents.list |
| Data Access (DATA_WRITE) audit logs | featurestores.entityTypes.importFeatureValues indexes.create indexes.patch indexes.removeDatapoints indexes.upsertDatapoints onlineEvaluators.create onlineEvaluators.update onlineEvaluators.delete ragFiles.delete ragFiles.import ragFiles.upload sandboxEnvironments.execute sessions.create sessions.update sessions.delete sessionEvents.append |
| System Event audit logs | InstanceVerification.LogEvidence |

### Class not verified

The source puts these operations in a class that doesn't match its own definitions (Notes); search the log types in the last column.

| Operation | Source's class | Log types to search |
|---|---|---|
| indexes.delete | Data Access (ADMIN_READ) | Admin Activity, Data Access (DATA_WRITE), Data Access (ADMIN_READ) |
| modelDevelopmentClusters.get | Admin Activity | Data Access (ADMIN_READ), Admin Activity |
| modelDevelopmentClusters.list | Admin Activity | Data Access (ADMIN_READ), Admin Activity |

## Notes

- Audit log types:
  - Admin Activity audit logs: Contents: "admin write" operations that write metadata or configuration information; Can you disable it?: No
  - Data Access audit logs: Contents: "admin read" operations that read metadata or configuration information, and "data read" and "data write" operations that read or write user-provided data; Can you disable it?: Disabled by default; must be explicitly enabled (the exception is BigQuery Data Access logs, which can't be disabled)
  - System Event audit logs: Contents: automated Google Cloud actions that modify the configuration of resources; Can you disable it?: No
  - Policy Denied audit logs (not on this page's source; Cloud Audit Logs overview, https://docs.cloud.google.com/logging/docs/audit, retrieved 2026-11-26): "log entries written when a Google Cloud service denies access to a user or service account because of a security policy violation"; "generated by default"; "You can't disable Policy Denied audit logs, but you can use exclusion filters to prevent Policy Denied audit logs from being stored in Cloud Logging." Cloud Audit Logs in general: the `gcp-observability` skill.
- Audit logs in a project contain only the resources directly in that project; folders, organizations and billing accounts contain the audit logs for the entity itself.
- The part of the log name after `/logs/` must be URL-encoded (`/` is written `%2F`).
- Log entry format: the `LogEntry` has `logName`, `resource`, `timestamp` and `protoPayload` (Corrected from the official docs: the source writes `timeStamp`; the Discovery field is `timestamp`, `logging.v2` `LogEntry`); the `protoPayload` is an `AuditLog` object whose `@type` is `"type.googleapis.com/google.cloud.audit.AuditLog"`, with `serviceName` and service-specific `serviceData` (earlier integrations) or `metadata` (later integrations). The caller IP is in `requestMetadata.callerIp` (`RequestMetadata.caller_ip` in the source); Logging might redact certain caller identities and IP addresses.
- Enabling: System Event and Admin Activity audit logs are always enabled, and Policy Denied audit logs are generated by default (above). Data Access audit logs are disabled by default and aren't written unless explicitly enabled (the exception is BigQuery).
- Permissions: `roles/logging.viewer` gives read-only access to Admin Activity, Policy Denied and System Event audit logs, not Data Access logs in the `_Default` bucket. `roles/logging.privateLogViewer` includes `roles/logging.viewer` plus the ability to read Data Access audit logs in the `_Default` bucket; if private logs are stored in user-defined buckets, any user who can read logs in those buckets can read them.
- Viewing: in Logs Explorer, `logName:"cloudaudit.googleapis.com"` filters by log name and `protoPayload."@type"="type.googleapis.com/google.cloud.audit.AuditLog"` by payload type. The source calls both "all audit logs", which covers every service, only in the resource you query and only the logs your role can view (above); for Agent Platform add `protoPayload.serviceName="aiplatform.googleapis.com"` (not in the official docs). Audit logs related to billing can only be read with the Google Cloud CLI or the Logging API.
- Routing: audit logs can be routed like other logs (Cloud Storage, BigQuery, Pub/Sub, aggregated sinks for an organization). Sinks that exclude Data Access audit logs can be created if they push projects over log allotments. Pricing is in the Cloud Logging sections of the Google Cloud Observability pricing page.
- The source also shows Console steps. Cloud Logging and Cloud Audit Logs in general belong to the `gcp-observability` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's filters match the audit logs of every service in the project; the source gives the service name as `aiplatform.googleapis.com`.
- Source inconsistency: the source (also on 2026-11-25) lists `indexes.delete` under Data Access (ADMIN_READ) and `modelDevelopmentClusters.get` / `.list` under Admin Activity, against its own definitions ("admin read" operations read metadata; Admin Activity logs are "admin write" operations); no other official page checked gives their log type, so they are listed under "Class not verified" with the source's class.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [access-control.md](./access-control.md)
- [cmek.md](./cmek.md)
