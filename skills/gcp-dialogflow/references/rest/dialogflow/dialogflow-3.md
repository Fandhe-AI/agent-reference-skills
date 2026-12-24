---
source:
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1
---

# Dialogflow API REST API (dialogflow) (part 3/4)

## Signature / Usage

Base URL: `https://dialogflow.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dialogflow.projects.locations.agents.flows.validate`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:validate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ValidateFlowRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3validateflowrequest), [`GoogleCloudDialogflowCxV3beta1ValidateFlowRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1validateflowrequest); Response: [`GoogleCloudDialogflowCxV3FlowValidationResult` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3flowvalidationresult), [`GoogleCloudDialogflowCxV3beta1FlowValidationResult` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1flowvalidationresult)

### `dialogflow.projects.locations.agents.flows.versions.compareVersions`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+baseVersion}:compareVersions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3CompareVersionsRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3compareversionsrequest), [`GoogleCloudDialogflowCxV3beta1CompareVersionsRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1compareversionsrequest); Response: [`GoogleCloudDialogflowCxV3CompareVersionsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3compareversionsresponse), [`GoogleCloudDialogflowCxV3beta1CompareVersionsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1compareversionsresponse)

### `dialogflow.projects.locations.agents.flows.versions.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Version` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3version), [`GoogleCloudDialogflowCxV3beta1Version` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1version); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.flows.versions.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.flows.versions.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Version` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3version), [`GoogleCloudDialogflowCxV3beta1Version` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1version)

### `dialogflow.projects.locations.agents.flows.versions.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListVersionsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listversionsresponse), [`GoogleCloudDialogflowCxV3beta1ListVersionsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listversionsresponse)

### `dialogflow.projects.locations.agents.flows.versions.load`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:load`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3LoadVersionRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3loadversionrequest), [`GoogleCloudDialogflowCxV3beta1LoadVersionRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1loadversionrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.flows.versions.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Version` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3version), [`GoogleCloudDialogflowCxV3beta1Version` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1version); Response: [`GoogleCloudDialogflowCxV3Version` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3version), [`GoogleCloudDialogflowCxV3beta1Version` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1version)

### `dialogflow.projects.locations.agents.generators.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/generators`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Generator` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generator), [`GoogleCloudDialogflowCxV3beta1Generator` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generator); Response: [`GoogleCloudDialogflowCxV3Generator` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generator), [`GoogleCloudDialogflowCxV3beta1Generator` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generator)

### `dialogflow.projects.locations.agents.generators.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.generators.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Generator` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generator), [`GoogleCloudDialogflowCxV3beta1Generator` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generator)

### `dialogflow.projects.locations.agents.generators.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/generators`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListGeneratorsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listgeneratorsresponse), [`GoogleCloudDialogflowCxV3beta1ListGeneratorsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listgeneratorsresponse)

### `dialogflow.projects.locations.agents.generators.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Generator` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generator), [`GoogleCloudDialogflowCxV3beta1Generator` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generator); Response: [`GoogleCloudDialogflowCxV3Generator` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generator), [`GoogleCloudDialogflowCxV3beta1Generator` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generator)

### `dialogflow.projects.locations.agents.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Agent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3agent), [`GoogleCloudDialogflowCxV3beta1Agent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1agent)

### `dialogflow.projects.locations.agents.getGenerativeSettings`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3GenerativeSettings` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generativesettings), [`GoogleCloudDialogflowCxV3beta1GenerativeSettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generativesettings)

### `dialogflow.projects.locations.agents.getValidationResult`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3AgentValidationResult` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3agentvalidationresult), [`GoogleCloudDialogflowCxV3beta1AgentValidationResult` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1agentvalidationresult)

### `dialogflow.projects.locations.agents.intents.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Intent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3intent), [`GoogleCloudDialogflowCxV3beta1Intent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1intent); Response: [`GoogleCloudDialogflowCxV3Intent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3intent), [`GoogleCloudDialogflowCxV3beta1Intent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1intent)

### `dialogflow.projects.locations.agents.intents.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.intents.export`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/intents:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ExportIntentsRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3exportintentsrequest), [`GoogleCloudDialogflowCxV3beta1ExportIntentsRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1exportintentsrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.intents.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Intent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3intent), [`GoogleCloudDialogflowCxV3beta1Intent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1intent)

### `dialogflow.projects.locations.agents.intents.import`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/intents:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ImportIntentsRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3importintentsrequest), [`GoogleCloudDialogflowCxV3beta1ImportIntentsRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1importintentsrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.intents.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListIntentsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listintentsresponse), [`GoogleCloudDialogflowCxV3beta1ListIntentsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listintentsresponse)

### `dialogflow.projects.locations.agents.intents.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Intent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3intent), [`GoogleCloudDialogflowCxV3beta1Intent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1intent); Response: [`GoogleCloudDialogflowCxV3Intent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3intent), [`GoogleCloudDialogflowCxV3beta1Intent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1intent)

### `dialogflow.projects.locations.agents.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/agents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListAgentsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listagentsresponse), [`GoogleCloudDialogflowCxV3beta1ListAgentsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listagentsresponse)

### `dialogflow.projects.locations.agents.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Agent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3agent), [`GoogleCloudDialogflowCxV3beta1Agent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1agent); Response: [`GoogleCloudDialogflowCxV3Agent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3agent), [`GoogleCloudDialogflowCxV3beta1Agent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1agent)
- Request body fields that not every version has (Discovery documents): `bigqueryExportSettings` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.playbooks.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/playbooks`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Playbook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbook), [`GoogleCloudDialogflowCxV3beta1Playbook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbook); Response: [`GoogleCloudDialogflowCxV3Playbook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbook), [`GoogleCloudDialogflowCxV3beta1Playbook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbook)
- Request body fields that not every version has (Discovery documents): `speechSettings` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.playbooks.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.playbooks.examples.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/examples`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Example` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3example), [`GoogleCloudDialogflowCxV3beta1Example` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1example); Response: [`GoogleCloudDialogflowCxV3Example` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3example), [`GoogleCloudDialogflowCxV3beta1Example` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1example)

### `dialogflow.projects.locations.agents.playbooks.examples.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.playbooks.examples.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Example` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3example), [`GoogleCloudDialogflowCxV3beta1Example` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1example)

### `dialogflow.projects.locations.agents.playbooks.examples.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/examples`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListExamplesResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listexamplesresponse), [`GoogleCloudDialogflowCxV3beta1ListExamplesResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listexamplesresponse)

### `dialogflow.projects.locations.agents.playbooks.examples.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Example` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3example), [`GoogleCloudDialogflowCxV3beta1Example` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1example); Response: [`GoogleCloudDialogflowCxV3Example` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3example), [`GoogleCloudDialogflowCxV3beta1Example` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1example)

### `dialogflow.projects.locations.agents.playbooks.export`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ExportPlaybookRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3exportplaybookrequest), [`GoogleCloudDialogflowCxV3beta1ExportPlaybookRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1exportplaybookrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.playbooks.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Playbook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbook), [`GoogleCloudDialogflowCxV3beta1Playbook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbook)

### `dialogflow.projects.locations.agents.playbooks.import`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/playbooks:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ImportPlaybookRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3importplaybookrequest), [`GoogleCloudDialogflowCxV3beta1ImportPlaybookRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1importplaybookrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.playbooks.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/playbooks`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListPlaybooksResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listplaybooksresponse), [`GoogleCloudDialogflowCxV3beta1ListPlaybooksResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listplaybooksresponse)

### `dialogflow.projects.locations.agents.playbooks.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Playbook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbook), [`GoogleCloudDialogflowCxV3beta1Playbook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbook); Response: [`GoogleCloudDialogflowCxV3Playbook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbook), [`GoogleCloudDialogflowCxV3beta1Playbook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbook)
- Request body fields that not every version has (Discovery documents): `speechSettings` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.playbooks.versions.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3PlaybookVersion` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbookversion), [`GoogleCloudDialogflowCxV3beta1PlaybookVersion` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbookversion); Response: [`GoogleCloudDialogflowCxV3PlaybookVersion` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbookversion), [`GoogleCloudDialogflowCxV3beta1PlaybookVersion` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbookversion)

### `dialogflow.projects.locations.agents.playbooks.versions.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.playbooks.versions.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3PlaybookVersion` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3playbookversion), [`GoogleCloudDialogflowCxV3beta1PlaybookVersion` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1playbookversion)

### `dialogflow.projects.locations.agents.playbooks.versions.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListPlaybookVersionsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listplaybookversionsresponse), [`GoogleCloudDialogflowCxV3beta1ListPlaybookVersionsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listplaybookversionsresponse)

### `dialogflow.projects.locations.agents.playbooks.versions.restore`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:restore`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3RestorePlaybookVersionRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3restoreplaybookversionrequest), [`GoogleCloudDialogflowCxV3beta1RestorePlaybookVersionRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1restoreplaybookversionrequest); Response: [`GoogleCloudDialogflowCxV3RestorePlaybookVersionResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3restoreplaybookversionresponse), [`GoogleCloudDialogflowCxV3beta1RestorePlaybookVersionResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1restoreplaybookversionresponse)

### `dialogflow.projects.locations.agents.restore`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:restore`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3RestoreAgentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3restoreagentrequest), [`GoogleCloudDialogflowCxV3beta1RestoreAgentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1restoreagentrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.sessions.detectIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:detectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3DetectIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentrequest), [`GoogleCloudDialogflowCxV3beta1DetectIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentrequest); Response: [`GoogleCloudDialogflowCxV3DetectIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentresponse), [`GoogleCloudDialogflowCxV3beta1DetectIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentresponse)
- Request body fields that not every version has (Discovery documents): `session` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.sessions.entityTypes.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype); Response: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype)

### `dialogflow.projects.locations.agents.sessions.entityTypes.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.sessions.entityTypes.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype)

### `dialogflow.projects.locations.agents.sessions.entityTypes.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListSessionEntityTypesResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listsessionentitytypesresponse), [`GoogleCloudDialogflowCxV3beta1ListSessionEntityTypesResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listsessionentitytypesresponse)

### `dialogflow.projects.locations.agents.sessions.entityTypes.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype); Response: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype)

### `dialogflow.projects.locations.agents.sessions.fulfillIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:fulfillIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3FulfillIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3fulfillintentrequest), [`GoogleCloudDialogflowCxV3beta1FulfillIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1fulfillintentrequest); Response: [`GoogleCloudDialogflowCxV3FulfillIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3fulfillintentresponse), [`GoogleCloudDialogflowCxV3beta1FulfillIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1fulfillintentresponse)

### `dialogflow.projects.locations.agents.sessions.matchIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:matchIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3MatchIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3matchintentrequest), [`GoogleCloudDialogflowCxV3beta1MatchIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1matchintentrequest); Response: [`GoogleCloudDialogflowCxV3MatchIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3matchintentresponse), [`GoogleCloudDialogflowCxV3beta1MatchIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1matchintentresponse)

### `dialogflow.projects.locations.agents.sessions.serverStreamingDetectIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:serverStreamingDetectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3DetectIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentrequest), [`GoogleCloudDialogflowCxV3beta1DetectIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentrequest); Response: [`GoogleCloudDialogflowCxV3DetectIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentresponse), [`GoogleCloudDialogflowCxV3beta1DetectIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentresponse)
- Request body fields that not every version has (Discovery documents): `session` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.sessions.submitAnswerFeedback`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:submitAnswerFeedback`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3SubmitAnswerFeedbackRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3submitanswerfeedbackrequest), [`GoogleCloudDialogflowCxV3beta1SubmitAnswerFeedbackRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1submitanswerfeedbackrequest); Response: [`GoogleCloudDialogflowCxV3AnswerFeedback` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3answerfeedback), [`GoogleCloudDialogflowCxV3beta1AnswerFeedback` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1answerfeedback)

### `dialogflow.projects.locations.agents.testCases.batchDelete`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/testCases:batchDelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3BatchDeleteTestCasesRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3batchdeletetestcasesrequest), [`GoogleCloudDialogflowCxV3beta1BatchDeleteTestCasesRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1batchdeletetestcasesrequest); Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.testCases.batchRun`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/testCases:batchRun`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3BatchRunTestCasesRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3batchruntestcasesrequest), [`GoogleCloudDialogflowCxV3beta1BatchRunTestCasesRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1batchruntestcasesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.testCases.calculateCoverage`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+agent}/testCases:calculateCoverage`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3CalculateCoverageResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3calculatecoverageresponse), [`GoogleCloudDialogflowCxV3beta1CalculateCoverageResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1calculatecoverageresponse)

### `dialogflow.projects.locations.agents.testCases.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/testCases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3TestCase` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3testcase), [`GoogleCloudDialogflowCxV3beta1TestCase` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1testcase); Response: [`GoogleCloudDialogflowCxV3TestCase` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3testcase), [`GoogleCloudDialogflowCxV3beta1TestCase` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1testcase)

### `dialogflow.projects.locations.agents.testCases.export`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/testCases:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ExportTestCasesRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3exporttestcasesrequest), [`GoogleCloudDialogflowCxV3beta1ExportTestCasesRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1exporttestcasesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.testCases.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3TestCase` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3testcase), [`GoogleCloudDialogflowCxV3beta1TestCase` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1testcase)

### `dialogflow.projects.locations.agents.testCases.import`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/testCases:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ImportTestCasesRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3importtestcasesrequest), [`GoogleCloudDialogflowCxV3beta1ImportTestCasesRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1importtestcasesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.testCases.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/testCases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListTestCasesResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listtestcasesresponse), [`GoogleCloudDialogflowCxV3beta1ListTestCasesResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listtestcasesresponse)

### `dialogflow.projects.locations.agents.testCases.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3TestCase` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3testcase), [`GoogleCloudDialogflowCxV3beta1TestCase` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1testcase); Response: [`GoogleCloudDialogflowCxV3TestCase` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3testcase), [`GoogleCloudDialogflowCxV3beta1TestCase` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1testcase)

### `dialogflow.projects.locations.agents.testCases.results.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3TestCaseResult` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3testcaseresult), [`GoogleCloudDialogflowCxV3beta1TestCaseResult` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1testcaseresult)

### `dialogflow.projects.locations.agents.testCases.results.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/results`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListTestCaseResultsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listtestcaseresultsresponse), [`GoogleCloudDialogflowCxV3beta1ListTestCaseResultsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listtestcaseresultsresponse)

### `dialogflow.projects.locations.agents.testCases.run`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:run`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3RunTestCaseRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3runtestcaserequest), [`GoogleCloudDialogflowCxV3beta1RunTestCaseRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1runtestcaserequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.tools.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/tools`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Tool` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3tool), [`GoogleCloudDialogflowCxV3beta1Tool` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1tool); Response: [`GoogleCloudDialogflowCxV3Tool` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3tool), [`GoogleCloudDialogflowCxV3beta1Tool` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1tool)
- Request body fields that not every version has (Discovery documents): `connectorSpec`, `extensionSpec` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.tools.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.tools.export`

- Versions: v3beta1
- `POST https://dialogflow.googleapis.com/v3beta1/{+parent}/tools:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowCxV3beta1ExportToolsRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.tools.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Tool` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3tool), [`GoogleCloudDialogflowCxV3beta1Tool` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1tool)

### `dialogflow.projects.locations.agents.tools.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/tools`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListToolsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listtoolsresponse), [`GoogleCloudDialogflowCxV3beta1ListToolsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listtoolsresponse)

### `dialogflow.projects.locations.agents.tools.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Tool` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3tool), [`GoogleCloudDialogflowCxV3beta1Tool` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1tool); Response: [`GoogleCloudDialogflowCxV3Tool` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3tool), [`GoogleCloudDialogflowCxV3beta1Tool` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1tool)
- Request body fields that not every version has (Discovery documents): `connectorSpec`, `extensionSpec` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.tools.versions.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ToolVersion` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3toolversion), [`GoogleCloudDialogflowCxV3beta1ToolVersion` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1toolversion); Response: [`GoogleCloudDialogflowCxV3ToolVersion` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3toolversion), [`GoogleCloudDialogflowCxV3beta1ToolVersion` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1toolversion)

### `dialogflow.projects.locations.agents.tools.versions.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.tools.versions.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ToolVersion` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3toolversion), [`GoogleCloudDialogflowCxV3beta1ToolVersion` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1toolversion)

### `dialogflow.projects.locations.agents.tools.versions.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListToolVersionsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listtoolversionsresponse), [`GoogleCloudDialogflowCxV3beta1ListToolVersionsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listtoolversionsresponse)

### `dialogflow.projects.locations.agents.tools.versions.restore`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:restore`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3RestoreToolVersionRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3restoretoolversionrequest), [`GoogleCloudDialogflowCxV3beta1RestoreToolVersionRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1restoretoolversionrequest); Response: [`GoogleCloudDialogflowCxV3RestoreToolVersionResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3restoretoolversionresponse), [`GoogleCloudDialogflowCxV3beta1RestoreToolVersionResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1restoretoolversionresponse)

### `dialogflow.projects.locations.agents.transitionRouteGroups.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/transitionRouteGroups`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup); Response: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup)

### `dialogflow.projects.locations.agents.transitionRouteGroups.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.transitionRouteGroups.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup)

### `dialogflow.projects.locations.agents.transitionRouteGroups.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/transitionRouteGroups`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListTransitionRouteGroupsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listtransitionroutegroupsresponse), [`GoogleCloudDialogflowCxV3beta1ListTransitionRouteGroupsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listtransitionroutegroupsresponse)

### `dialogflow.projects.locations.agents.transitionRouteGroups.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup); Response: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup)

### `dialogflow.projects.locations.agents.updateGenerativeSettings`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3GenerativeSettings` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generativesettings), [`GoogleCloudDialogflowCxV3beta1GenerativeSettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generativesettings); Response: [`GoogleCloudDialogflowCxV3GenerativeSettings` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3generativesettings), [`GoogleCloudDialogflowCxV3beta1GenerativeSettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1generativesettings)

### `dialogflow.projects.locations.agents.validate`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:validate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ValidateAgentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3validateagentrequest), [`GoogleCloudDialogflowCxV3beta1ValidateAgentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1validateagentrequest); Response: [`GoogleCloudDialogflowCxV3AgentValidationResult` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3agentvalidationresult), [`GoogleCloudDialogflowCxV3beta1AgentValidationResult` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1agentvalidationresult)

### `dialogflow.projects.locations.agents.webhooks.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/webhooks`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Webhook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3webhook), [`GoogleCloudDialogflowCxV3beta1Webhook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1webhook); Response: [`GoogleCloudDialogflowCxV3Webhook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3webhook), [`GoogleCloudDialogflowCxV3beta1Webhook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1webhook)

### `dialogflow.projects.locations.agents.webhooks.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.webhooks.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Webhook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3webhook), [`GoogleCloudDialogflowCxV3beta1Webhook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1webhook)

### `dialogflow.projects.locations.agents.webhooks.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/webhooks`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListWebhooksResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listwebhooksresponse), [`GoogleCloudDialogflowCxV3beta1ListWebhooksResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listwebhooksresponse)

### `dialogflow.projects.locations.agents.webhooks.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Webhook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3webhook), [`GoogleCloudDialogflowCxV3beta1Webhook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1webhook); Response: [`GoogleCloudDialogflowCxV3Webhook` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3webhook), [`GoogleCloudDialogflowCxV3beta1Webhook` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1webhook)

### `dialogflow.projects.locations.answerRecords.get`

- Versions: v2beta1
- `GET https://dialogflow.googleapis.com/v2beta1/{+name}`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2beta1AnswerRecord`

### `dialogflow.projects.locations.answerRecords.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/answerRecords`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListAnswerRecordsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listanswerrecordsresponse), [`GoogleCloudDialogflowV2beta1ListAnswerRecordsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listanswerrecordsresponse)

### `dialogflow.projects.locations.answerRecords.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2AnswerRecord` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2answerrecord), [`GoogleCloudDialogflowV2beta1AnswerRecord` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1answerrecord); Response: [`GoogleCloudDialogflowV2AnswerRecord` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2answerrecord), [`GoogleCloudDialogflowV2beta1AnswerRecord` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1answerrecord)

### `dialogflow.projects.locations.companionAgents.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/companionAgents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2CompanionAgent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2companionagent), [`GoogleCloudDialogflowV2beta1CompanionAgent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1companionagent); Response: [`GoogleCloudDialogflowV2CompanionAgent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2companionagent), [`GoogleCloudDialogflowV2beta1CompanionAgent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1companionagent)

### `dialogflow.projects.locations.companionAgents.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.companionAgents.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2CompanionAgent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2companionagent), [`GoogleCloudDialogflowV2beta1CompanionAgent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1companionagent)

### `dialogflow.projects.locations.companionAgents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/companionAgents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListCompanionAgentsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listcompanionagentsresponse), [`GoogleCloudDialogflowV2beta1ListCompanionAgentsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listcompanionagentsresponse)

### `dialogflow.projects.locations.companionAgents.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2CompanionAgent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2companionagent), [`GoogleCloudDialogflowV2beta1CompanionAgent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1companionagent); Response: [`GoogleCloudDialogflowV2CompanionAgent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2companionagent), [`GoogleCloudDialogflowV2beta1CompanionAgent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1companionagent)

### `dialogflow.projects.locations.conversationDatasets.create`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+parent}/conversationDatasets`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ConversationDataset`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationDatasets.delete`

- Versions: v2
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationDatasets.get`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ConversationDataset`

### `dialogflow.projects.locations.conversationDatasets.importConversationData`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:importConversationData`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ImportConversationDataRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationDatasets.list`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversationDatasets`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationDatasetsResponse`

### `dialogflow.projects.locations.conversationModels.create`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+parent}/conversationModels`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ConversationModel`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationModels.delete`

- Versions: v2
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationModels.deploy`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:deploy`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2DeployConversationModelRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationModels.evaluations.create`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+parent}/evaluations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2CreateConversationModelEvaluationRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationModels.evaluations.get`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ConversationModelEvaluation`

### `dialogflow.projects.locations.conversationModels.evaluations.list`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+parent}/evaluations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationModelEvaluationsResponse`

### `dialogflow.projects.locations.conversationModels.get`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ConversationModel`

### `dialogflow.projects.locations.conversationModels.list`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversationModels`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationModelsResponse`

### `dialogflow.projects.locations.conversationModels.undeploy`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:undeploy`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2UndeployConversationModelRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationProfiles.clearSuggestionFeatureConfig`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversationProfile}:clearSuggestionFeatureConfig`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ClearSuggestionFeatureConfigRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2clearsuggestionfeatureconfigrequest), [`GoogleCloudDialogflowV2beta1ClearSuggestionFeatureConfigRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1clearsuggestionfeatureconfigrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversationProfiles.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/conversationProfiles`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ConversationProfile` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversationprofile), [`GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversationprofile); Response: [`GoogleCloudDialogflowV2ConversationProfile` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversationprofile), [`GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversationprofile)
- Request body fields that not every version has (Discovery documents): `useBidiStreaming` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.conversationProfiles.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.conversationProfiles.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ConversationProfile` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversationprofile), [`GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversationprofile)

### `dialogflow.projects.locations.conversationProfiles.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversationProfiles`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListConversationProfilesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listconversationprofilesresponse), [`GoogleCloudDialogflowV2beta1ListConversationProfilesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listconversationprofilesresponse)

### `dialogflow.projects.locations.conversationProfiles.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ConversationProfile` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversationprofile), [`GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversationprofile); Response: [`GoogleCloudDialogflowV2ConversationProfile` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversationprofile), [`GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversationprofile)
- Request body fields that not every version has (Discovery documents): `useBidiStreaming` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.conversationProfiles.setSuggestionFeatureConfig`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversationProfile}:setSuggestionFeatureConfig`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SetSuggestionFeatureConfigRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2setsuggestionfeatureconfigrequest), [`GoogleCloudDialogflowV2beta1SetSuggestionFeatureConfigRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1setsuggestionfeatureconfigrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.conversations.complete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+name}:complete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2CompleteConversationRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2completeconversationrequest), [`GoogleCloudDialogflowV2beta1CompleteConversationRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1completeconversationrequest); Response: [`GoogleCloudDialogflowV2Conversation` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversation), [`GoogleCloudDialogflowV2beta1Conversation` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversation)

### `dialogflow.projects.locations.conversations.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/conversations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Conversation` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversation), [`GoogleCloudDialogflowV2beta1Conversation` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversation); Response: [`GoogleCloudDialogflowV2Conversation` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversation), [`GoogleCloudDialogflowV2beta1Conversation` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversation)

### `dialogflow.projects.locations.conversations.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Conversation` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2conversation), [`GoogleCloudDialogflowV2beta1Conversation` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1conversation)

### `dialogflow.projects.locations.conversations.ingestContextReferences`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversation}:ingestContextReferences`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2IngestContextReferencesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2ingestcontextreferencesrequest), [`GoogleCloudDialogflowV2beta1IngestContextReferencesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1ingestcontextreferencesrequest); Response: [`GoogleCloudDialogflowV2IngestContextReferencesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2ingestcontextreferencesresponse), [`GoogleCloudDialogflowV2beta1IngestContextReferencesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1ingestcontextreferencesresponse)

### `dialogflow.projects.locations.conversations.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListConversationsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listconversationsresponse), [`GoogleCloudDialogflowV2beta1ListConversationsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listconversationsresponse)

### `dialogflow.projects.locations.conversations.messages.batchCreate`

- Versions: v2beta1
- `POST https://dialogflow.googleapis.com/v2beta1/{+parent}/messages:batchCreate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2beta1BatchCreateMessagesRequest`; Response: `GoogleCloudDialogflowV2beta1BatchCreateMessagesResponse`

### `dialogflow.projects.locations.conversations.messages.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/messages`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListMessagesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listmessagesresponse), [`GoogleCloudDialogflowV2beta1ListMessagesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listmessagesresponse)

### `dialogflow.projects.locations.conversations.participants.analyzeContent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+participant}:analyzeContent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2AnalyzeContentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2analyzecontentrequest), [`GoogleCloudDialogflowV2beta1AnalyzeContentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1analyzecontentrequest); Response: [`GoogleCloudDialogflowV2AnalyzeContentResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2analyzecontentresponse), [`GoogleCloudDialogflowV2beta1AnalyzeContentResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1analyzecontentresponse)
- Request body fields that not every version has (Discovery documents): `cxCurrentPage`, `intentInput`, `messageSendTime` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.conversations.participants.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/participants`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Participant` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2participant), [`GoogleCloudDialogflowV2beta1Participant` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1participant); Response: [`GoogleCloudDialogflowV2Participant` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2participant), [`GoogleCloudDialogflowV2beta1Participant` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1participant)
- Request body fields that not every version has (Discovery documents): `sipRecordingMediaLabel` (v2 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.conversations.participants.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Participant` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2participant), [`GoogleCloudDialogflowV2beta1Participant` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1participant)

### Example request

Generated from the Discovery entry of `dialogflow.projects.locations.agents.flows.versions.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v3/projects/PROJECT/locations/LOCATION/agents/AGENT/flows/FLOW/versions/VERSION HTTP/1.1
Host: dialogflow.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dialogflow.projects.locations.agents.flows.validate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |

### `dialogflow.projects.locations.agents.flows.versions.compareVersions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `baseVersion` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.flows.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |

### `dialogflow.projects.locations.agents.flows.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.flows.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.flows.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListVersionsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.flows.versions.load` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.flows.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/versions/{versionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.generators.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.generators.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/generators/{generatorsId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.generators.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/generators/{generatorsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.generators.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListGeneratorsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.generators.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/generators/{generatorsId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.getGenerativeSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/generativeSettings`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.getValidationResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/validationResult`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.intents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.intents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/intents/{intentsId}`. |

### `dialogflow.projects.locations.agents.intents.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.intents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/intents/{intentsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.intents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.intents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_PARTIAL`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListIntentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.intents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/intents/{intentsId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListAgentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.playbooks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.playbooks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |

### `dialogflow.projects.locations.agents.playbooks.examples.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |

### `dialogflow.projects.locations.agents.playbooks.examples.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}/examples/{examplesId}`. |

### `dialogflow.projects.locations.agents.playbooks.examples.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}/examples/{examplesId}`. |

### `dialogflow.projects.locations.agents.playbooks.examples.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListExamplesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.playbooks.examples.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}/examples/{examplesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.playbooks.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |

### `dialogflow.projects.locations.agents.playbooks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |

### `dialogflow.projects.locations.agents.playbooks.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.playbooks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListPlaybooksResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.playbooks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.playbooks.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |

### `dialogflow.projects.locations.agents.playbooks.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.playbooks.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.playbooks.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListPlaybookVersionsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.playbooks.versions.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/playbooks/{playbooksId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.sessions.detectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.sessions.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.sessions.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agents.sessions.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agents.sessions.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListSessionEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.sessions.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.sessions.fulfillIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.sessions.matchIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.sessions.serverStreamingDetectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.sessions.submitAnswerFeedback` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.testCases.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.testCases.batchRun` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.testCases.calculateCoverage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `agent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `type` | query | string enum | no | — Values: `COVERAGE_TYPE_UNSPECIFIED`, `INTENT`, `PAGE_TRANSITION`, `TRANSITION_ROUTE_GROUP`. |

### `dialogflow.projects.locations.agents.testCases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.testCases.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.testCases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/testCases/{testCasesId}`. |

### `dialogflow.projects.locations.agents.testCases.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.testCases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListTestCasesResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | — Values: `TEST_CASE_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `dialogflow.projects.locations.agents.testCases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/testCases/{testCasesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.testCases.results.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/testCases/{testCasesId}/results/{resultsId}`. |

### `dialogflow.projects.locations.agents.testCases.results.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/testCases/{testCasesId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListTestCaseResultsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.testCases.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/testCases/{testCasesId}`. |

### `dialogflow.projects.locations.agents.tools.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.tools.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.tools.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.tools.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}`. |

### `dialogflow.projects.locations.agents.tools.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListToolsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.tools.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.tools.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}`. |

### `dialogflow.projects.locations.agents.tools.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}/versions/{versionsId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.tools.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.tools.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListToolVersionsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.tools.versions.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tools/{toolsId}/versions/{versionsId}`. |

### `dialogflow.projects.locations.agents.transitionRouteGroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.transitionRouteGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/transitionRouteGroups/{transitionRouteGroupsId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.transitionRouteGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/transitionRouteGroups/{transitionRouteGroupsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.transitionRouteGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListTransitionRouteGroupsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.transitionRouteGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/transitionRouteGroups/{transitionRouteGroupsId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.updateGenerativeSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/generativeSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.validate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.webhooks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.webhooks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/webhooks/{webhooksId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.webhooks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/webhooks/{webhooksId}`. |

### `dialogflow.projects.locations.agents.webhooks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListWebhooksResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.webhooks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/webhooks/{webhooksId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.answerRecords.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/answerRecords/{answerRecordsId}`. |

### `dialogflow.projects.locations.answerRecords.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListAnswerRecordsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.answerRecords.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/answerRecords/{answerRecordsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.companionAgents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `companionAgentId` | query | string | no | — |

### `dialogflow.projects.locations.companionAgents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/companionAgents/{companionAgentsId}`. |

### `dialogflow.projects.locations.companionAgents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/companionAgents/{companionAgentsId}`. |

### `dialogflow.projects.locations.companionAgents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListCompanionAgentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.companionAgents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/companionAgents/{companionAgentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.conversationDatasets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.conversationDatasets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationDatasets/{conversationDatasetsId}`. |

### `dialogflow.projects.locations.conversationDatasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationDatasets/{conversationDatasetsId}`. |

### `dialogflow.projects.locations.conversationDatasets.importConversationData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationDatasets/{conversationDatasetsId}`. |

### `dialogflow.projects.locations.conversationDatasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationDatasetsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.conversationModels.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.conversationModels.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.locations.conversationModels.deploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.locations.conversationModels.evaluations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.locations.conversationModels.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationModels/{conversationModelsId}/evaluations/{evaluationsId}`. |

### `dialogflow.projects.locations.conversationModels.evaluations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationModels/{conversationModelsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationModelEvaluationsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.conversationModels.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.locations.conversationModels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationModelsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.conversationModels.undeploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.locations.conversationProfiles.clearSuggestionFeatureConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationProfile` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.locations.conversationProfiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.conversationProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.locations.conversationProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.locations.conversationProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationProfilesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.conversationProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationProfiles/{conversationProfilesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.conversationProfiles.setSuggestionFeatureConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationProfile` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.locations.conversations.complete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.conversations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `conversationId` | query | string | no | — |

### `dialogflow.projects.locations.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.conversations.ingestContextReferences` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.conversations.messages.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.conversations.messages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListMessagesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.conversations.participants.analyzeContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `participant` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.locations.conversations.participants.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.conversations.participants.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/participants/{participantsId}`. |

## Notes

- Generated from the Discovery document(s) v3, v2, v3beta1, v2beta1 of `dialogflow` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dialogflow.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3.json, v2 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json, v3beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3beta1.json, v2beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dialogflow/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `dialogflow.projects.locations.answerRecords.get`. Avoid them in new code.
- Regional endpoints: the Discovery documents (`dialogflow` v3 revision 20261106, v2 revision 20261106, v3beta1 revision 20261106, v2beta1 revision 20261106) each list 1 endpoint of the form `https://dialogflow.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://dialogflow.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dialogflow.us.rep.googleapis.com/`) and keep the path.
- Source: https://dialogflow.googleapis.com/$discovery/rest?version=v3, https://dialogflow.googleapis.com/$discovery/rest?version=v2, https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1, https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
