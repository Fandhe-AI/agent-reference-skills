---
source: https://docs.cloud.google.com/apigee/docs/apihub/curations
---

# Curations (Default and Custom)

This page applies to **Apigee** and **Apigee hybrid**. Curation is the process of transforming and enriching the API metadata ingested by plugins so that API information from different sources is consistent and usable for governance, discovery and management. It generates a unique identifier for each API, the *API fingerprint*, used to identify and track APIs across multiple runtime projects attached to API hub. Custom curations override the default curation of a plugin instance with logic built in Application Integration.

## Signature / Usage

### Describe a curation

The source describes the Console flow for setting up curations; the matching gcloud command to inspect one is below.

```bash
gcloud apihub curations describe my-curation \
    --project=my-project --location=us-central1
```

### Set up a custom curation

1. Create an integration in Application Integration: in **Integrations**, **Create integration** (name, optional description, **Region** the same as your API hub instance), then configure integration variables using the `ApiData` definition as input and output task variables, add an API trigger and tasks for the curation logic, and click **Publish**. The integration uses the **Collect API** endpoint to retrieve the API metadata.
2. In API hub, go to **Settings > Curations > Setup a new curation**, optionally **Specify ID**, enter **Display name** and **Description**, and under **Associate an existing integration** choose the published **Integration** and the API **Trigger ID**. Click **Create curation**.

## Options / Props

### Curation types

| Type | Description |
|---|---|
| Default curation | The basic level, auto-selected during plugin instance creation. Identifies and merges duplicate APIs with the same `fingerprint` into a single entity in API hub. For plugin-ingested APIs, API hub populates `fingerprint`; if the plugin does not set one, API hub derives it by converting the display name to lowercase and replacing spaces with hyphens (`Products-API` becomes `products-api`). |
| Custom curation | Your own logic for identifying duplicate APIs and transforming or enriching metadata, built as an integration in Application Integration (add metadata, transform values, map fields). |

### Prerequisites and constraints

| Item | Description |
|---|---|
| Application Integration | Provisioned in your Google Cloud project; it must be in the same Google Cloud project and region as your API hub instance. |
| Curation ID | Optional; 4 to 500 characters, only `/[A-Z][a-z][0-9]-/.` characters; API hub generates a unique ID if you do not provide one. |
| Integration status | Only published integrations can be associated for curations. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/curations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/create-curations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/curations/describe (gcloud 593.0.0 help)
- Default curation applies only to APIs created by plugins. A manually created API has no automatically set `fingerprint`, so default curation does not merge it with a plugin-ingested API of the same display name; two separate API entries appear.
- Example from the source: a plugin instance attached to `project-alpha (production)` and `project-beta (development)`, both with an `Orders` API, gets one `Orders` API with two deployments under default curation; a custom curation that prefixes the project name (`alpha-Orders`, `beta-Orders`) ingests them as two separate APIs.
- The source also shows the Console steps and an image of the curation listed under **Manage curations**.
- Distance: building the integration (tasks, API trigger, variables) is covered by `gcp-integration` (Application Integration).
- ID characters: the Discovery document's `curationId` parameter (`projects.locations.curations.create`) says "This value should be 4-500 characters, and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `curation_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/curate_service.proto`) says "This value should be 4-500 characters, and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above gives `/[A-Z][a-z][0-9]-/.`, without `_`, which the proto comment includes.

## Related

- [plugin-instances.md](./plugin-instances.md)
- [custom-plugins.md](./custom-plugins.md)
