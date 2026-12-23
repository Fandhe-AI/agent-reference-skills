---
source: https://firebase.google.com/docs/extensions/publishers/access
---

# Access and IAM roles for extensions

Each installed instance of an extension runs as its own service account. Authors list the IAM roles that account needs, with a reason for each, in the `roles` section of `extension.yaml`.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but after that date you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration. Extension users: see [Migrate as a user](./users-migrate.md). Extension authors: see [Migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

An extension that listens to a Realtime Database path, updates a user's email, and sends a notification needs no database role (listening is not an interaction):

```yaml
# extension.yaml
...

# Roles assigned to the extension's service account by Firebase during installation
roles:
  - role: firebaseauth.admin
    reason: Required to update the email address of the user account

  - role: firebasenotifications.admin
    reason: Required to send a notification that the email address has been updated

...
```

Limit a role to one resource with `resource`, here a single bucket:

```yaml
roles:
  - role: storage.objectCreator
    reason: Needed in order to write
    resource: projects/${PROJECT_ID}/buckets/${STORAGE_BUCKET}
```

## Options / Props

| Field (`roles[]`) | Type | Description |
| --- | --- | --- |
| `role` (required) | string | Name of the IAM role the extension needs |
| `reason` (required) | string | Why the access is needed, in enough detail for users to understand it |
| `resource` (optional) | string | Resource whose IAM policy gets the role. Default `projects/${project_id}`. Supports `projects/{project_id}` and `projects/{project_id}/buckets/{bucket_id}` |

### Supported roles: Firebase products

| Interacts with | Assign one of |
| --- | --- |
| Cloud Firestore | `datastore.importExportAdmin`, `datastore.indexAdmin`, `datastore.owner`, `datastore.user`, `datastore.viewer` |
| Cloud Storage for Firebase | `storage.admin`, `storage.objectAdmin`, `storage.objectCreator`, `storage.objectViewer` |
| Firebase App Distribution | `firebaseappdistro.admin`, `firebaseappdistro.viewer` |
| Firebase Authentication | `firebaseauth.admin`, `firebaseauth.viewer` |
| Firebase A/⁠B Testing | `firebaseabt.admin`, `firebaseabt.viewer` |
| Firebase Cloud Messaging | `firebasenotifications.admin`, `firebasenotifications.viewer` (see Notes) |
| Firebase Crashlytics | `firebasecrashlytics.admin`, `firebasecrashlytics.viewer` |
| Firebase Hosting | `firebasehosting.admin`, `firebasehosting.viewer` |
| Firebase In‑App Messaging | `firebaseinappmessaging.admin`, `firebaseinappmessaging.viewer` |
| Firebase ML | `firebaseml.admin`, `firebaseml.viewer` |
| Firebase Performance Monitoring | `firebaseperformance.viewer`, `firebaseperformance.reader`, `firebaseperformance.writer` |
| Firebase Realtime Database | `firebasedatabase.admin`, `firebasedatabase.viewer` |
| Security rules | `firebaserules.viewer`, `firebaserules.developer`, `firebaserules.deployer` |
| Google Analytics | `firebaseanalytics.admin`, `firebaseanalytics.viewer` |

### Supported roles: Google Cloud products

| Interacts with | Assign one of |
| --- | --- |
| Actions | `actions.Admin`, `actions.Viewer` |
| Apigee | `apigee.analyticsAgent`, `apigee.analyticsEditor`, `apigee.analyticsViewer`, `apigee.apiCreator`, `apigee.deployer`, `apigee.developerAdmin`, `apigee.readOnlyAdmin`, `apigee.synchronizerManager` |
| App Engine | `appengine.appAdmin`, `appengine.appViewer`, `appengine.codeViewer`, `appengine.deployer`, `appengine.serviceAdmin` |
| AutoML | `automl.editor`, `automl.predictor`, `automl.viewer` |
| BigQuery | `bigquery.connectionAdmin`, `bigquery.connectionUser`, `bigquery.dataEditor`, `bigquery.dataOwner`, `bigquery.dataViewer`, `bigquery.jobUser`, `bigquery.metadataViewer`, `bigquery.readSessionUser`, `bigquery.user` |
| Cloud Bigtable | `bigtable.reader`, `bigtable.user`, `bigtable.viewer` |
| Billing | `billing.viewer` |
| Hangout Chats | `chat.owner`, `chat.reader` |
| Cloud Asset | `cloudasset.owner`, `cloudasset.viewer` |
| Cloud Data Fusion | `datafusion.admin`, `datafusion.viewer` |
| Cloud Debugger | `clouddebugger.agent`, `clouddebugger.user` |
| Cloud Functions | `cloudfunctions.invoker`, `cloudfunctions.viewer` |
| Cloud IAP | `iap.admin`, `iap.httpsResourceAccessor`, `iap.settingsAdmin`, `iap.tunnelResourceAccessor` |
| Cloud IoT | `cloudiot.deviceController`, `cloudiot.editor`, `cloudiot.provisioner`, `cloudiot.viewer` |
| Stackdriver Profiler | `cloudprofiler.agent`, `cloudprofiler.user` |
| Cloud Scheduler | `cloudscheduler.admin`, `cloudscheduler.jobRunner`, `cloudscheduler.viewer` |
| Cloud Security Scanner | `cloudsecurityscanner.editor`, `cloudsecurityscanner.runner`, `cloudsecurityscanner.viewer` |
| Cloud SQL | `cloudsql.client`, `cloudsql.editor`, `cloudsql.viewer` |
| Cloud Trace | `cloudtrace.admin`, `cloudtrace.agent`, `cloudtrace.user` |
| Dataflow | `dataflow.developer`, `dataflow.viewer`, `dataflow.worker` |
| Dialogflow | `dialogflow.admin`, `dialogflow.client`, `dialogflow.reader` |
| Cloud Data Loss Prevention | `dlp.reader`, `dlp.user` |
| Error Reporting | `errorreporting.user`, `errorreporting.viewer`, `errorreporting.writer` |
| Eventarc | `eventarc.publisher`, `eventarc.eventReceiver` |
| Cloud Filestore | `file.editor`, `file.viewer` |
| Logging | `logging.configWriter`, `logging.logWriter`, `logging.privateLogViewer`, `logging.viewer` |
| Machine Learning Engine | `ml.developer`, `ml.jobOwner`, `ml.modelOwner`, `ml.modelUser`, `ml.operationOwner`, `ml.viewer` |
| Monitoring | `monitoring.editor`, `monitoring.metricWriter`, `monitoring.viewer` |
| AI Notebooks | `notebooks.admin`, `notebooks.viewer` |
| Pub/Sub | `pubsub.editor`, `pubsub.publisher`, `pubsub.subscriber`, `pubsub.viewer` |
| Memorystore Redis | `redis.editor`, `redis.viewer` |
| Cloud Run | `run.invoker` |
| Source | `source.reader`, `source.writer` |
| Cloud Spanner | `spanner.databaseAdmin`, `spanner.databaseReader`, `spanner.databaseUser`, `spanner.viewer` |
| Service Usage | `serviceusage.apiKeysMetadataViewer` |
| Cloud Storage Transfer Service | `storagetransfer.user`, `storagetransfer.viewer` |
| Cloud Transcoder | `transcoder.admin`, `transcoder.viewer` |
| Vertex AI | `aiplatform.user` |
| Other | `identitytoolkit.admin`, `identitytoolkit.viewer` |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/access (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- **Caution:** strictly limit access to the scope of the extension's tasks; assign only roles that are absolutely necessary. Users accept each role during installation and may be less likely to install an extension that asks for too many.
- **Note:** Extensions currently don't support any roles that permit sending FCM messages. As a workaround, use the [FCM REST API](https://firebase.google.com/docs/reference/fcm/rest/v1/projects.messages/send).
- Service accounts have the form `ext-extension-instance-id@project-id.iam.gserviceaccount.com`. Firebase creates one per instance at installation and deletes it at uninstall.

### Choose roles

- Product the extension *interacts* with (for example writes to Realtime Database): add a role (`firebasedatabase.admin`).
- Product the extension only *listens* to for a triggering event: no role.
- Pick the role by the action: `storage.objectCreator` can create objects but not view, delete, or overwrite them; those need `storage.objectAdmin`.
- Role descriptions: [Firebase roles](https://firebase.google.com/docs/projects/iam/roles-predefined-product), [Google Cloud roles](https://cloud.google.com/iam/docs/roles-permissions), or the console's [IAM & Admin panel](https://console.cloud.google.com/iam-admin/roles).

## Related

- [Write functions for an extension](./publishers-functions.md)
- [Permissions granted to an extension](./permissions-granted-to-extension.md)
- [Build an extension](./publishers.md)
