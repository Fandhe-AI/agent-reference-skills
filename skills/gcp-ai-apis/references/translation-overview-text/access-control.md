---
source: https://docs.cloud.google.com/translate/docs/access-control
---

# Control access with IAM

The Cloud Translation - Advanced API (v3) uses Identity and Access Management (IAM) to control access: assign one or more IAM roles to a principal to grant permissions. Custom roles can combine any permissions, for example creating glossaries or managing custom models.

## Signature / Usage

Calls to the Advanced (v3) API run as the authenticated principal, so that principal needs one of the roles below.

Snippet taken from https://docs.cloud.google.com/translate/docs/translate-text

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID:translateText
```

## Options / Props

### Predefined roles for v3

| Role | Description | Permissions |
|---|---|---|
| `roles/cloudtranslate.admin` (Cloud Translation API Admin) | Full access to all Cloud Translation resources | Same list as the Editor role (see below), per the source |
| `roles/cloudtranslate.editor` (Cloud Translation API Editor) | Editor of all Cloud Translation resources | `automl.models.get`, `automl.models.predict`, `cloudtranslate.*` (adaptiveMtDatasets create / delete / get / import / list / predict; adaptiveMtFiles delete / get / list; adaptiveMtSentences.list; customModels create / delete / get / list / predict; datasets create / delete / export / get / import / list; generalModels batchDocPredict / batchPredict / docPredict / get / predict; glossaries batchDocPredict / batchPredict / create / delete / docPredict / get / list / predict / update; glossaryentries create / delete / get / list / update; languageDetectionModels.predict; locations get / list; operations cancel / delete / get / list / wait), `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| `roles/cloudtranslate.user` (Cloud Translation API User) | User of Cloud Translation and AutoML models | `automl.models.get`, `automl.models.predict`, `cloudtranslate.adaptiveMtDatasets.get` / `.list` / `.predict`, `cloudtranslate.adaptiveMtFiles.get` / `.list`, `cloudtranslate.adaptiveMtSentences.list`, `cloudtranslate.customModels.get` / `.list` / `.predict`, `cloudtranslate.datasets.get` / `.list`, `cloudtranslate.generalModels.*`, `cloudtranslate.glossaries.batchDocPredict` / `.batchPredict` / `.docPredict` / `.get` / `.list` / `.predict`, `cloudtranslate.glossaryentries.get` / `.list`, `cloudtranslate.languageDetectionModels.predict`, `cloudtranslate.locations.*`, `cloudtranslate.operations.get` / `.list` / `.wait`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| `roles/cloudtranslate.viewer` (Cloud Translation API Viewer) | Viewer of all Translation resources | `automl.models.get`, `cloudtranslate.adaptiveMtDatasets.get` / `.list`, `cloudtranslate.adaptiveMtFiles.get` / `.list`, `cloudtranslate.adaptiveMtSentences.list`, `cloudtranslate.customModels.get` / `.list`, `cloudtranslate.datasets.get` / `.list`, `cloudtranslate.generalModels.get`, `cloudtranslate.glossaries.get` / `.list`, `cloudtranslate.glossaryentries.get` / `.list`, `cloudtranslate.locations.*`, `cloudtranslate.operations.get` / `.list` / `.wait`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |

### Service agent role

| Role | Description | Permissions |
|---|---|---|
| `roles/cloudtranslate.serviceAgent` (Cloud Translation API Service Agent) | Gives Cloud Translation Service Account access to consumer resources | `automl.datasets.export`, `automl.datasets.get`, `automl.datasets.list`, `automl.models.get`, `automl.models.list`, `automl.operations.get`, `storage.buckets.get`, `storage.objects.create`, `storage.objects.get`, `storage.objects.list` |

## Notes

- Cloud Translation - Basic (v2) supports authentication through IAM but not authorization; granular IAM permissions cannot be specified for Basic.
- Warning from the source: do not grant service agent roles to any principals except service agents.
- In the source, the Admin permission list is the same as the Editor list.
- IAM in general (granting roles, service accounts, custom roles) is covered by `gcp-foundation`; the machine-generated IAM reference for `cloudtranslate` lists the roles and permissions.
- Snippet taken from https://docs.cloud.google.com/translate/docs/translate-text
- To create custom roles, see https://docs.cloud.google.com/iam/docs/creating-custom-roles; to grant a role on a project, see https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access#single-role.
- Source: https://docs.cloud.google.com/translate/docs/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-overview.md](./api-overview.md)
- [migrate-to-v3.md](./migrate-to-v3.md)
