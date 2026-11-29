---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/visionai
---

# Vision AI IAM roles and permissions (part 1/2)

## Signature / Usage

Predefined roles of `visionai` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `visionai.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/visionai.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### VisionAI Admin (`roles/visionai.admin`)

- Launch stage: Beta
- Full access to Vision AI all resources.
- Permissions (135): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `visionai.analyses.create`, `visionai.analyses.delete`, `visionai.analyses.get`, `visionai.analyses.getIamPolicy`, `visionai.analyses.list`, `visionai.analyses.setIamPolicy`, `visionai.analyses.update`, `visionai.annotations.create`, `visionai.annotations.delete`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.annotations.update`, `visionai.applications.create`, `visionai.applications.delete`, `visionai.applications.deploy`, `visionai.applications.get`, `visionai.applications.list`, `visionai.applications.undeploy`, `visionai.applications.update`, `visionai.assets.analyze`, `visionai.assets.clip`, `visionai.assets.create`, `visionai.assets.delete`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.index`, `visionai.assets.ingest`, `visionai.assets.list`, `visionai.assets.removeIndex`, `visionai.assets.search`, `visionai.assets.update`, `visionai.assets.upload`, `visionai.clusters.create`, `visionai.clusters.delete`, `visionai.clusters.get`, `visionai.clusters.getIamPolicy`, `visionai.clusters.list`, `visionai.clusters.setIamPolicy`, `visionai.clusters.update`, `visionai.clusters.watch`, `visionai.corpora.analyze`, `visionai.corpora.create`, `visionai.corpora.delete`, `visionai.corpora.get`, `visionai.corpora.import`, `visionai.corpora.list`, `visionai.corpora.suggest`, `visionai.corpora.update`, `visionai.dataSchemas.create`, `visionai.dataSchemas.delete`, `visionai.dataSchemas.get`, `visionai.dataSchemas.list`, `visionai.dataSchemas.update`, `visionai.dataSchemas.validate`, `visionai.drafts.create`, `visionai.drafts.delete`, `visionai.drafts.get`, `visionai.drafts.list`, `visionai.drafts.update`, `visionai.events.create`, `visionai.events.delete`, `visionai.events.get`, `visionai.events.getIamPolicy`, `visionai.events.list`, `visionai.events.setIamPolicy`, `visionai.events.update`, `visionai.indexEndpoints.create`, `visionai.indexEndpoints.delete`, `visionai.indexEndpoints.deploy`, `visionai.indexEndpoints.get`, `visionai.indexEndpoints.list`, `visionai.indexEndpoints.search`, `visionai.indexEndpoints.undeploy`, `visionai.indexEndpoints.update`, `visionai.indexes.create`, `visionai.indexes.delete`, `visionai.indexes.get`, `visionai.indexes.list`, `visionai.indexes.update`, `visionai.indexes.viewAssets`, `visionai.instances.get`, `visionai.instances.list`, `visionai.locations.get`, `visionai.locations.list`, `visionai.operations.cancel`, `visionai.operations.delete`, `visionai.operations.get`, `visionai.operations.list`, `visionai.operations.wait`, `visionai.operators.create`, `visionai.operators.delete`, `visionai.operators.get`, `visionai.operators.getIamPolicy`, `visionai.operators.list`, `visionai.operators.setIamPolicy`, `visionai.operators.update`, `visionai.processors.create`, `visionai.processors.delete`, `visionai.processors.get`, `visionai.processors.list`, `visionai.processors.listPrebuilt`, `visionai.processors.update`, `visionai.searchConfigs.create`, `visionai.searchConfigs.delete`, `visionai.searchConfigs.get`, `visionai.searchConfigs.list`, `visionai.searchConfigs.update`, `visionai.series.acquireLease`, `visionai.series.create`, `visionai.series.delete`, `visionai.series.get`, `visionai.series.getIamPolicy`, `visionai.series.list`, `visionai.series.receive`, `visionai.series.releaseLease`, `visionai.series.renewLease`, `visionai.series.send`, `visionai.series.setIamPolicy`, `visionai.series.update`, `visionai.streams.create`, `visionai.streams.delete`, `visionai.streams.get`, `visionai.streams.getIamPolicy`, `visionai.streams.list`, `visionai.streams.receive`, `visionai.streams.send`, `visionai.streams.setIamPolicy`, `visionai.streams.update`, `visionai.uistreams.create`, `visionai.uistreams.delete`, `visionai.uistreams.generateStreamThumbnails`, `visionai.uistreams.get`, `visionai.uistreams.list`

#### VisionAI Editor (`roles/visionai.editor`)

- Launch stage: Beta
- Edit access to Vision AI all resources.
- Permissions (129): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `visionai.analyses.create`, `visionai.analyses.delete`, `visionai.analyses.get`, `visionai.analyses.getIamPolicy`, `visionai.analyses.list`, `visionai.analyses.update`, `visionai.annotations.create`, `visionai.annotations.delete`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.annotations.update`, `visionai.applications.create`, `visionai.applications.delete`, `visionai.applications.deploy`, `visionai.applications.get`, `visionai.applications.list`, `visionai.applications.undeploy`, `visionai.applications.update`, `visionai.assets.analyze`, `visionai.assets.clip`, `visionai.assets.create`, `visionai.assets.delete`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.index`, `visionai.assets.ingest`, `visionai.assets.list`, `visionai.assets.removeIndex`, `visionai.assets.search`, `visionai.assets.update`, `visionai.assets.upload`, `visionai.clusters.create`, `visionai.clusters.delete`, `visionai.clusters.get`, `visionai.clusters.getIamPolicy`, `visionai.clusters.list`, `visionai.clusters.update`, `visionai.clusters.watch`, `visionai.corpora.analyze`, `visionai.corpora.create`, `visionai.corpora.delete`, `visionai.corpora.get`, `visionai.corpora.import`, `visionai.corpora.list`, `visionai.corpora.suggest`, `visionai.corpora.update`, `visionai.dataSchemas.create`, `visionai.dataSchemas.delete`, `visionai.dataSchemas.get`, `visionai.dataSchemas.list`, `visionai.dataSchemas.update`, `visionai.dataSchemas.validate`, `visionai.drafts.create`, `visionai.drafts.delete`, `visionai.drafts.get`, `visionai.drafts.list`, `visionai.drafts.update`, `visionai.events.create`, `visionai.events.delete`, `visionai.events.get`, `visionai.events.getIamPolicy`, `visionai.events.list`, `visionai.events.update`, `visionai.indexEndpoints.create`, `visionai.indexEndpoints.delete`, `visionai.indexEndpoints.deploy`, `visionai.indexEndpoints.get`, `visionai.indexEndpoints.list`, `visionai.indexEndpoints.search`, `visionai.indexEndpoints.undeploy`, `visionai.indexEndpoints.update`, `visionai.indexes.create`, `visionai.indexes.delete`, `visionai.indexes.get`, `visionai.indexes.list`, `visionai.indexes.update`, `visionai.indexes.viewAssets`, `visionai.instances.get`, `visionai.instances.list`, `visionai.locations.get`, `visionai.locations.list`, `visionai.operations.cancel`, `visionai.operations.delete`, `visionai.operations.get`, `visionai.operations.list`, `visionai.operations.wait`, `visionai.operators.create`, `visionai.operators.delete`, `visionai.operators.get`, `visionai.operators.getIamPolicy`, `visionai.operators.list`, `visionai.operators.update`, `visionai.processors.create`, `visionai.processors.delete`, `visionai.processors.get`, `visionai.processors.list`, `visionai.processors.listPrebuilt`, `visionai.processors.update`, `visionai.searchConfigs.create`, `visionai.searchConfigs.delete`, `visionai.searchConfigs.get`, `visionai.searchConfigs.list`, `visionai.searchConfigs.update`, `visionai.series.acquireLease`, `visionai.series.create`, `visionai.series.delete`, `visionai.series.get`, `visionai.series.getIamPolicy`, `visionai.series.list`, `visionai.series.receive`, `visionai.series.releaseLease`, `visionai.series.renewLease`, `visionai.series.send`, `visionai.series.update`, `visionai.streams.create`, `visionai.streams.delete`, `visionai.streams.get`, `visionai.streams.getIamPolicy`, `visionai.streams.list`, `visionai.streams.receive`, `visionai.streams.send`, `visionai.streams.update`, `visionai.uistreams.create`, `visionai.uistreams.delete`, `visionai.uistreams.generateStreamThumbnails`, `visionai.uistreams.get`, `visionai.uistreams.list`

#### VisionAI Viewer (`roles/visionai.viewer`)

- Launch stage: Beta
- View access to Vision AI all resources.
- Permissions (56): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `visionai.analyses.get`, `visionai.analyses.getIamPolicy`, `visionai.analyses.list`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.applications.get`, `visionai.applications.list`, `visionai.assets.clip`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.list`, `visionai.assets.search`, `visionai.clusters.get`, `visionai.clusters.getIamPolicy`, `visionai.clusters.list`, `visionai.corpora.get`, `visionai.corpora.list`, `visionai.corpora.suggest`, `visionai.dataSchemas.get`, `visionai.dataSchemas.list`, `visionai.dataSchemas.validate`, `visionai.drafts.get`, `visionai.drafts.list`, `visionai.events.get`, `visionai.events.getIamPolicy`, `visionai.events.list`, `visionai.indexEndpoints.get`, `visionai.indexEndpoints.list`, `visionai.indexEndpoints.search`, `visionai.indexes.get`, `visionai.indexes.list`, `visionai.indexes.viewAssets`, `visionai.instances.get`, `visionai.instances.list`, `visionai.locations.get`, `visionai.locations.list`, `visionai.operations.get`, `visionai.operations.list`, `visionai.operators.get`, `visionai.operators.getIamPolicy`, `visionai.operators.list`, `visionai.processors.get`, `visionai.processors.list`, `visionai.processors.listPrebuilt`, `visionai.searchConfigs.get`, `visionai.searchConfigs.list`, `visionai.series.get`, `visionai.series.getIamPolicy`, `visionai.series.list`, `visionai.streams.get`, `visionai.streams.getIamPolicy`, `visionai.streams.list`, `visionai.uistreams.get`, `visionai.uistreams.list`

#### Vision AI Analysis Editor (`roles/visionai.analysisEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Analyses.
- Permissions (5): `visionai.analyses.create`, `visionai.analyses.delete`, `visionai.analyses.get`, `visionai.analyses.list`, `visionai.analyses.update`

#### Vision AI Analysis Viewer (`roles/visionai.analysisViewer`)

- Launch stage: Beta
- Access to read Vision AI Analyses.
- Permissions (2): `visionai.analyses.get`, `visionai.analyses.list`

#### VisionAI Warehouse Annotation Editor (`roles/visionai.annotationEditor`)

- Launch stage: Beta
- Grants access to edit media asset annotations into the Warehouse.
- Permissions (5): `visionai.annotations.create`, `visionai.annotations.delete`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.annotations.update`

#### VisionAI Warehouse Annotation Viewer (`roles/visionai.annotationViewer`)

- Launch stage: Beta
- Grants access to view media asset annotations into the Warehouse.
- Permissions (2): `visionai.annotations.get`, `visionai.annotations.list`

#### Vision AI Application Editor (`roles/visionai.applicationEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Applications.
- Permissions (14): `visionai.applications.create`, `visionai.applications.delete`, `visionai.applications.deploy`, `visionai.applications.get`, `visionai.applications.list`, `visionai.applications.undeploy`, `visionai.applications.update`, `visionai.drafts.create`, `visionai.drafts.delete`, `visionai.drafts.get`, `visionai.drafts.list`, `visionai.drafts.update`, `visionai.instances.get`, `visionai.instances.list`

#### Vision AI Application Viewer (`roles/visionai.applicationViewer`)

- Launch stage: Beta
- Access to read Vision AI Applications.
- Permissions (6): `visionai.applications.get`, `visionai.applications.list`, `visionai.drafts.get`, `visionai.drafts.list`, `visionai.instances.get`, `visionai.instances.list`

#### VisionAI Warehouse Asset Creator (`roles/visionai.assetCreator`)

- Launch stage: Beta
- Grants access to ingest media assets into the Warehouse.
- Permissions (2): `visionai.assets.create`, `visionai.assets.ingest`

#### VisionAI Warehouse Asset Editor (`roles/visionai.assetEditor`)

- Launch stage: Beta
- Grants access to edit media assets into the Warehouse.
- Permissions (13): `visionai.assets.analyze`, `visionai.assets.clip`, `visionai.assets.create`, `visionai.assets.delete`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.index`, `visionai.assets.ingest`, `visionai.assets.list`, `visionai.assets.removeIndex`, `visionai.assets.search`, `visionai.assets.update`, `visionai.assets.upload`

#### VisionAI Warehouse Asset Viewer (`roles/visionai.assetViewer`)

- Launch stage: Beta
- Grants access to view media assets into the Warehouse.
- Permissions (3): `visionai.assets.get`, `visionai.assets.list`, `visionai.assets.search`

#### Vision AI Cluster Editor (`roles/visionai.clusterEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Cluster.
- Permissions (6): `visionai.clusters.create`, `visionai.clusters.delete`, `visionai.clusters.get`, `visionai.clusters.list`, `visionai.clusters.update`, `visionai.clusters.watch`

#### Vision AI Cluster Viewer (`roles/visionai.clusterViewer`)

- Launch stage: Beta
- Access to read Vision AI Clusters.
- Permissions (2): `visionai.clusters.get`, `visionai.clusters.list`

#### VisionAI Warehouse Corpus Administrator (`roles/visionai.corpusAdmin`)

- Launch stage: Beta
- Full control to everything in a corpus including corpus access control.
- Permissions (45): `visionai.annotations.create`, `visionai.annotations.delete`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.annotations.update`, `visionai.assets.analyze`, `visionai.assets.clip`, `visionai.assets.create`, `visionai.assets.delete`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.index`, `visionai.assets.ingest`, `visionai.assets.list`, `visionai.assets.removeIndex`, `visionai.assets.search`, `visionai.assets.update`, `visionai.assets.upload`, `visionai.corpora.analyze`, `visionai.corpora.create`, `visionai.corpora.delete`, `visionai.corpora.get`, `visionai.corpora.import`, `visionai.corpora.list`, `visionai.corpora.suggest`, `visionai.corpora.update`, `visionai.dataSchemas.create`, `visionai.dataSchemas.delete`, `visionai.dataSchemas.get`, `visionai.dataSchemas.list`, `visionai.dataSchemas.update`, `visionai.dataSchemas.validate`, `visionai.indexes.create`, `visionai.indexes.delete`, `visionai.indexes.get`, `visionai.indexes.list`, `visionai.indexes.update`, `visionai.indexes.viewAssets`, `visionai.operations.get`, `visionai.operations.list`, `visionai.searchConfigs.create`, `visionai.searchConfigs.delete`, `visionai.searchConfigs.get`, `visionai.searchConfigs.list`, `visionai.searchConfigs.update`

#### VisionAI Warehouse Corpus Editor (`roles/visionai.corpusEditor`)

- Launch stage: Beta
- Read-write access to everything in a corpus.
- Permissions (45): `visionai.annotations.create`, `visionai.annotations.delete`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.annotations.update`, `visionai.assets.analyze`, `visionai.assets.clip`, `visionai.assets.create`, `visionai.assets.delete`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.index`, `visionai.assets.ingest`, `visionai.assets.list`, `visionai.assets.removeIndex`, `visionai.assets.search`, `visionai.assets.update`, `visionai.assets.upload`, `visionai.corpora.analyze`, `visionai.corpora.create`, `visionai.corpora.delete`, `visionai.corpora.get`, `visionai.corpora.import`, `visionai.corpora.list`, `visionai.corpora.suggest`, `visionai.corpora.update`, `visionai.dataSchemas.create`, `visionai.dataSchemas.delete`, `visionai.dataSchemas.get`, `visionai.dataSchemas.list`, `visionai.dataSchemas.update`, `visionai.dataSchemas.validate`, `visionai.indexes.create`, `visionai.indexes.delete`, `visionai.indexes.get`, `visionai.indexes.list`, `visionai.indexes.update`, `visionai.indexes.viewAssets`, `visionai.operations.get`, `visionai.operations.list`, `visionai.searchConfigs.create`, `visionai.searchConfigs.delete`, `visionai.searchConfigs.get`, `visionai.searchConfigs.list`, `visionai.searchConfigs.update`

#### VisionAI Warehouse Corpus Viewer (`roles/visionai.corpusViewer`)

- Launch stage: Beta
- Grants access to view everything in a corpus.
- Permissions (20): `visionai.annotations.get`, `visionai.annotations.list`, `visionai.assets.clip`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.list`, `visionai.assets.search`, `visionai.corpora.get`, `visionai.corpora.list`, `visionai.corpora.suggest`, `visionai.dataSchemas.get`, `visionai.dataSchemas.list`, `visionai.dataSchemas.validate`, `visionai.indexes.get`, `visionai.indexes.list`, `visionai.indexes.viewAssets`, `visionai.operations.get`, `visionai.operations.list`, `visionai.searchConfigs.get`, `visionai.searchConfigs.list`

#### VisionAI Warehouse Corpus Writer (`roles/visionai.corpusWriter`)

- Launch stage: Beta
- Grants access to create/update/delete everything in a corpus.
- Permissions (33): `visionai.annotations.create`, `visionai.annotations.delete`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.annotations.update`, `visionai.assets.analyze`, `visionai.assets.clip`, `visionai.assets.create`, `visionai.assets.delete`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.index`, `visionai.assets.ingest`, `visionai.assets.list`, `visionai.assets.removeIndex`, `visionai.assets.search`, `visionai.assets.update`, `visionai.assets.upload`, `visionai.corpora.analyze`, `visionai.corpora.delete`, `visionai.corpora.import`, `visionai.corpora.update`, `visionai.dataSchemas.create`, `visionai.dataSchemas.delete`, `visionai.dataSchemas.update`, `visionai.indexes.create`, `visionai.indexes.delete`, `visionai.indexes.update`, `visionai.operations.get`, `visionai.operations.list`, `visionai.searchConfigs.create`, `visionai.searchConfigs.delete`, `visionai.searchConfigs.update`

#### Vision AI Event Editor (`roles/visionai.eventEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Events.
- Permissions (5): `visionai.events.create`, `visionai.events.delete`, `visionai.events.get`, `visionai.events.list`, `visionai.events.update`

#### Vision AI Event Viewer (`roles/visionai.eventViewer`)

- Launch stage: Beta
- Access to read Vision AI Events.
- Permissions (2): `visionai.events.get`, `visionai.events.list`

#### VisionAI Warehouse IndexEndpoint Administrator (`roles/visionai.indexEndpointAdmin`)

- Launch stage: Beta
- Full control of all Media Warehouse resources and permissions.
- Permissions (8): `visionai.indexEndpoints.create`, `visionai.indexEndpoints.delete`, `visionai.indexEndpoints.deploy`, `visionai.indexEndpoints.get`, `visionai.indexEndpoints.list`, `visionai.indexEndpoints.search`, `visionai.indexEndpoints.undeploy`, `visionai.indexEndpoints.update`

#### VisionAI Warehouse IndexEndpoint Editor (`roles/visionai.indexEndpointEditor`)

- Launch stage: Beta
- Read, write and create access to all index endpoints level resources.
- Permissions (8): `visionai.indexEndpoints.create`, `visionai.indexEndpoints.delete`, `visionai.indexEndpoints.deploy`, `visionai.indexEndpoints.get`, `visionai.indexEndpoints.list`, `visionai.indexEndpoints.search`, `visionai.indexEndpoints.undeploy`, `visionai.indexEndpoints.update`

#### VisionAI Warehouse IndexEndpoint Viewer (`roles/visionai.indexEndpointViewer`)

- Launch stage: Beta
- Grants access to view all index endpoint resources and be able to search on them. (ReadOnly)
- Permissions (3): `visionai.indexEndpoints.get`, `visionai.indexEndpoints.list`, `visionai.indexEndpoints.search`

#### VisionAI Warehouse IndexEndpoint Writer (`roles/visionai.indexEndpointWriter`)

- Launch stage: Beta
- Grants access to perform update, delete, deploy and undeploy operations on the index endpoint.
- Permissions (4): `visionai.indexEndpoints.delete`, `visionai.indexEndpoints.deploy`, `visionai.indexEndpoints.undeploy`, `visionai.indexEndpoints.update`

#### Vision AI Operator Editor (`roles/visionai.operatorEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Operators.
- Permissions (5): `visionai.operators.create`, `visionai.operators.delete`, `visionai.operators.get`, `visionai.operators.list`, `visionai.operators.update`

#### Vision AI Operator Viewer (`roles/visionai.operatorViewer`)

- Launch stage: Beta
- Access to read Vision AI Operators.
- Permissions (2): `visionai.operators.get`, `visionai.operators.list`

#### Vision AI Packet Receiver (`roles/visionai.packetReceiver`)

- Launch stage: Beta
- Access to read Vision AI Series.
- Permissions (6): `visionai.clusters.watch`, `visionai.series.acquireLease`, `visionai.series.receive`, `visionai.series.releaseLease`, `visionai.series.renewLease`, `visionai.streams.receive`

#### Vision AI Packet Sender (`roles/visionai.packetSender`)

- Launch stage: Beta
- Packet sender to the series.
- Permissions (5): `visionai.series.acquireLease`, `visionai.series.releaseLease`, `visionai.series.renewLease`, `visionai.series.send`, `visionai.streams.send`

#### Vision AI Processor Editor (`roles/visionai.processorEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Processors.
- Permissions (6): `visionai.processors.create`, `visionai.processors.delete`, `visionai.processors.get`, `visionai.processors.list`, `visionai.processors.listPrebuilt`, `visionai.processors.update`

#### Vision AI Processor Viewer (`roles/visionai.processorViewer`)

- Launch stage: Beta
- Access to read Vision AI Processors.
- Permissions (3): `visionai.processors.get`, `visionai.processors.list`, `visionai.processors.listPrebuilt`

#### Vision AI RetailCatalog Editor (`roles/visionai.retailcatalogEditor`)

- Launch stage: Beta
- Access to read and write Vision AI RetailCatalogs.
- Permissions: none listed on the source page.

#### Vision AI RetailCatalog Viewer (`roles/visionai.retailcatalogViewer`)

- Launch stage: Beta
- Access to read Vision AI RetailCatalogs.
- Permissions: none listed on the source page.

#### Vision AI RetailEndpoint Editor (`roles/visionai.retailendpointEditor`)

- Launch stage: Beta
- Access to read and write Vision AI RetailEndpoints.
- Permissions: none listed on the source page.

#### Vision AI RetailEndpoint Viewer (`roles/visionai.retailendpointViewer`)

- Launch stage: Beta
- Access to read Vision AI RetailEndpoints.
- Permissions: none listed on the source page.

#### Vision AI Series Editor (`roles/visionai.seriesEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Series.
- Permissions (13): `visionai.clusters.watch`, `visionai.series.acquireLease`, `visionai.series.create`, `visionai.series.delete`, `visionai.series.get`, `visionai.series.list`, `visionai.series.receive`, `visionai.series.releaseLease`, `visionai.series.renewLease`, `visionai.series.send`, `visionai.series.update`, `visionai.streams.receive`, `visionai.streams.send`

#### Vision AI Series Viewer (`roles/visionai.seriesViewer`)

- Launch stage: Beta
- Access to read Vision AI Series.
- Permissions (2): `visionai.series.get`, `visionai.series.list`

#### Vision AI Stream Editor (`roles/visionai.streamEditor`)

- Launch stage: Beta
- Access to read and write Vision AI Streams.
- Permissions (13): `visionai.clusters.watch`, `visionai.series.acquireLease`, `visionai.series.receive`, `visionai.series.releaseLease`, `visionai.series.renewLease`, `visionai.series.send`, `visionai.streams.create`, `visionai.streams.delete`, `visionai.streams.get`, `visionai.streams.list`, `visionai.streams.receive`, `visionai.streams.send`, `visionai.streams.update`

#### Vision AI Stream Viewer (`roles/visionai.streamViewer`)

- Launch stage: Beta
- Access to read Vision AI Streams.
- Permissions (2): `visionai.streams.get`, `visionai.streams.list`

#### Vision AI UI Stream Editor (`roles/visionai.uiStreamEditor`)

- Launch stage: Beta
- Access to read \& write Vision AI UI Streams.
- Permissions (5): `visionai.uistreams.create`, `visionai.uistreams.delete`, `visionai.uistreams.generateStreamThumbnails`, `visionai.uistreams.get`, `visionai.uistreams.list`

#### Vision AI UI Stream Viewer (`roles/visionai.uiStreamViewer`)

- Launch stage: Beta
- Access to read Vision AI UI Streams.
- Permissions (2): `visionai.uistreams.get`, `visionai.uistreams.list`

#### Cloud Vision AI Service Agent (`roles/visionai.serviceAgent`)

- Grants Cloud Vision AI service account permissions to manage resources in consumer project
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (174): `aiplatform.endpoints.predict`, `aiplatform.models.export`, `aiplatform.models.get`, `bigquery.datasets.create`, `bigquery.datasets.get`, `bigquery.jobs.create`, `bigquery.jobs.get`, `bigquery.models.export`, `bigquery.readsessions.create`, `bigquery.tables.create`, `bigquery.tables.export`, `bigquery.tables.get`, `bigquery.tables.getData`, `bigquery.tables.update`, `bigquery.tables.updateData`, `bigtable.tables.get`, `bigtable.tables.list`, `bigtable.tables.readRows`, `cloudfunctions.functions.get`, `cloudfunctions.functions.invoke`, `cloudfunctions.functions.list`, `compute.machineTypes.get`, `logging.logEntries.create`, `monitoring.metricDescriptors.create`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.timeSeries.create`, `pubsub.subscriptions.consume`, `pubsub.subscriptions.create`, `pubsub.subscriptions.delete`, `pubsub.subscriptions.get`, `pubsub.subscriptions.list`, `pubsub.subscriptions.update`, `pubsub.topics.attachSubscription`, `pubsub.topics.create`, `pubsub.topics.delete`, `pubsub.topics.get`, `pubsub.topics.list`, `pubsub.topics.publish`, `pubsub.topics.update`, `run.jobs.run`, `run.routes.invoke`, `serviceusage.services.use`, `storage.buckets.create`, `storage.buckets.delete`, `storage.buckets.get`, `storage.buckets.list`, `storage.folders.create`, `storage.folders.delete`, `storage.folders.get`, `storage.folders.list`, `storage.folders.rename`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`, `visionai.analyses.create`, `visionai.analyses.delete`, `visionai.analyses.get`, `visionai.analyses.list`, `visionai.analyses.update`, `visionai.annotations.create`, `visionai.annotations.delete`, `visionai.annotations.get`, `visionai.annotations.list`, `visionai.annotations.update`, `visionai.applications.create`, `visionai.applications.delete`, `visionai.applications.deploy`, `visionai.applications.get`, `visionai.applications.list`, `visionai.applications.undeploy`, `visionai.applications.update`, `visionai.assets.analyze`, `visionai.assets.clip`, `visionai.assets.create`, `visionai.assets.delete`, `visionai.assets.generateHlsUri`, `visionai.assets.get`, `visionai.assets.index`, `visionai.assets.ingest`, `visionai.assets.list`, `visionai.assets.removeIndex`, `visionai.assets.search`, `visionai.assets.update`, `visionai.assets.upload`, `visionai.clusters.create`, `visionai.clusters.delete`, `visionai.clusters.get`, `visionai.clusters.list`, `visionai.clusters.update`, `visionai.clusters.watch`, `visionai.corpora.analyze`, `visionai.corpora.create`, `visionai.corpora.delete`, `visionai.corpora.get`, `visionai.corpora.import`, `visionai.corpora.list`, `visionai.corpora.suggest`, `visionai.corpora.update`, `visionai.dataSchemas.create`, `visionai.dataSchemas.delete`, `visionai.dataSchemas.get`, `visionai.dataSchemas.list`, `visionai.dataSchemas.update`, `visionai.dataSchemas.validate`, `visionai.drafts.create`, `visionai.drafts.delete`, `visionai.drafts.get`, `visionai.drafts.list`, `visionai.drafts.update`, `visionai.events.create`, `visionai.events.delete`, `visionai.events.get`, `visionai.events.list`, `visionai.events.update`, `visionai.indexEndpoints.create`, `visionai.indexEndpoints.delete`, `visionai.indexEndpoints.deploy`, `visionai.indexEndpoints.get`, `visionai.indexEndpoints.list`, `visionai.indexEndpoints.search`, `visionai.indexEndpoints.undeploy`, `visionai.indexEndpoints.update`, `visionai.indexes.create`, `visionai.indexes.delete`, `visionai.indexes.get`, `visionai.indexes.list`, `visionai.indexes.update`, `visionai.indexes.viewAssets`, `visionai.instances.get`, `visionai.instances.list`, `visionai.operations.get`, `visionai.operations.list`, `visionai.operators.create`, `visionai.operators.delete`, `visionai.operators.get`, `visionai.operators.list`, `visionai.operators.update`, `visionai.processors.create`, `visionai.processors.delete`, `visionai.processors.get`, `visionai.processors.list`, `visionai.processors.update`, `visionai.searchConfigs.create`, `visionai.searchConfigs.delete`, `visionai.searchConfigs.get`, `visionai.searchConfigs.list`, `visionai.searchConfigs.update`, `visionai.series.acquireLease`, `visionai.series.create`, `visionai.series.delete`, `visionai.series.get`, `visionai.series.list`, `visionai.series.receive`, `visionai.series.releaseLease`, `visionai.series.renewLease`, `visionai.series.send`, `visionai.series.update`, `visionai.streams.create`, `visionai.streams.delete`, `visionai.streams.get`, `visionai.streams.list`, `visionai.streams.receive`, `visionai.streams.send`, `visionai.streams.update`, `visionai.uistreams.create`, `visionai.uistreams.delete`, `visionai.uistreams.generateStreamThumbnails`, `visionai.uistreams.get`, `visionai.uistreams.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/visionai.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `visionai.analyses.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.analysisEditor` (+1 service agent role) |
| `visionai.analyses.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.analysisEditor` (+1 service agent role) |
| `visionai.analyses.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.analysisEditor`, `roles/visionai.analysisViewer` (+1 service agent role) |
| `visionai.analyses.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `visionai.analyses.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.analysisEditor`, `roles/visionai.analysisViewer` (+1 service agent role) |
| `visionai.analyses.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/visionai.admin` |
| `visionai.analyses.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.analysisEditor` (+1 service agent role) |
| `visionai.annotations.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.annotationEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.annotations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.annotationEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.annotations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.annotationEditor`, `roles/visionai.annotationViewer`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.annotations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.annotationEditor`, `roles/visionai.annotationViewer`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.annotations.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.annotationEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.applications.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.applications.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.applications.deploy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.applications.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.applicationEditor`, `roles/visionai.applicationViewer` (+1 service agent role) |
| `visionai.applications.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.applicationEditor`, `roles/visionai.applicationViewer` (+1 service agent role) |
| `visionai.applications.undeploy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.applications.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.assets.analyze` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.clip` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetCreator`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.generateHlsUri` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.assetEditor`, `roles/visionai.assetViewer`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.index` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.ingest` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetCreator`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.assetEditor`, `roles/visionai.assetViewer`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.removeIndex` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.assetEditor`, `roles/visionai.assetViewer`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.assets.upload` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.assetEditor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.clusters.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.clusterEditor` (+1 service agent role) |
| `visionai.clusters.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.clusterEditor` (+1 service agent role) |
| `visionai.clusters.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.clusterEditor`, `roles/visionai.clusterViewer` (+1 service agent role) |
| `visionai.clusters.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `visionai.clusters.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.clusterEditor`, `roles/visionai.clusterViewer` (+1 service agent role) |
| `visionai.clusters.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/visionai.admin` |
| `visionai.clusters.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.clusterEditor` (+1 service agent role) |
| `visionai.clusters.watch` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/iam.supportUser`, `roles/visionai.clusterEditor`, `roles/visionai.packetReceiver`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.corpora.analyze` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.corpora.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor` (+1 service agent role) |
| `visionai.corpora.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.corpora.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.corpora.import` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.corpora.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.corpora.suggest` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.corpora.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.dataSchemas.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.dataSchemas.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.dataSchemas.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.dataSchemas.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.dataSchemas.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.dataSchemas.validate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.drafts.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.drafts.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.drafts.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.applicationEditor`, `roles/visionai.applicationViewer` (+1 service agent role) |
| `visionai.drafts.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.applicationEditor`, `roles/visionai.applicationViewer` (+1 service agent role) |
| `visionai.drafts.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.applicationEditor` (+1 service agent role) |
| `visionai.events.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.eventEditor` (+1 service agent role) |
| `visionai.events.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.eventEditor` (+1 service agent role) |
| `visionai.events.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.eventEditor`, `roles/visionai.eventViewer` (+1 service agent role) |
| `visionai.events.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `visionai.events.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.eventEditor`, `roles/visionai.eventViewer` (+1 service agent role) |
| `visionai.events.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/visionai.admin` |
| `visionai.events.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.eventEditor` (+1 service agent role) |
| `visionai.indexEndpoints.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor` (+1 service agent role) |
| `visionai.indexEndpoints.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor`, `roles/visionai.indexEndpointWriter` (+1 service agent role) |
| `visionai.indexEndpoints.deploy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor`, `roles/visionai.indexEndpointWriter` (+1 service agent role) |
| `visionai.indexEndpoints.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor`, `roles/visionai.indexEndpointViewer` (+1 service agent role) |
| `visionai.indexEndpoints.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor`, `roles/visionai.indexEndpointViewer` (+1 service agent role) |
| `visionai.indexEndpoints.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor`, `roles/visionai.indexEndpointViewer` (+1 service agent role) |
| `visionai.indexEndpoints.undeploy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor`, `roles/visionai.indexEndpointWriter` (+1 service agent role) |
| `visionai.indexEndpoints.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.indexEndpointAdmin`, `roles/visionai.indexEndpointEditor`, `roles/visionai.indexEndpointWriter` (+1 service agent role) |
| `visionai.indexes.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.indexes.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.indexes.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.indexes.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.indexes.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.indexes.viewAssets` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.instances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.applicationEditor`, `roles/visionai.applicationViewer` (+1 service agent role) |
| `visionai.instances.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.applicationEditor`, `roles/visionai.applicationViewer` (+1 service agent role) |
| `visionai.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser` |
| `visionai.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `visionai.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor` |
| `visionai.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor` |
| `visionai.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.operations.wait` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/iam.supportUser` |
| `visionai.operators.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.operatorEditor` (+1 service agent role) |
| `visionai.operators.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.operatorEditor` (+1 service agent role) |
| `visionai.operators.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.operatorEditor`, `roles/visionai.operatorViewer` (+1 service agent role) |
| `visionai.operators.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `visionai.operators.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.operatorEditor`, `roles/visionai.operatorViewer` (+1 service agent role) |
| `visionai.operators.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/visionai.admin` |
| `visionai.operators.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.operatorEditor` (+1 service agent role) |
| `visionai.processors.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.processorEditor` (+1 service agent role) |
| `visionai.processors.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.processorEditor` (+1 service agent role) |
| `visionai.processors.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.processorEditor`, `roles/visionai.processorViewer` (+1 service agent role) |
| `visionai.processors.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.processorEditor`, `roles/visionai.processorViewer` (+1 service agent role) |
| `visionai.processors.listPrebuilt` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.processorEditor`, `roles/visionai.processorViewer` |
| `visionai.processors.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.processorEditor` (+1 service agent role) |
| `visionai.searchConfigs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.searchConfigs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.searchConfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |

## Notes

- Roles and permissions of the `visionai` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/visionai (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
