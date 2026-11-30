---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/overview
---

# Apigee local development with Cloud Code for VS Code: overview, setup and first proxy

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Cloud Code is an extension that integrates Apigee API development, testing and deployment into the Visual Studio Code (VS Code) IDE, including unit and manual testing against the Apigee Emulator (local runtime). During local development you build and verify API proxies with the Apigee Emulator. During archive deployment (Preview) you deploy an archive that contains the complete environment and API proxy configuration to Apigee for integration testing and release.

This page merges the overview, setup, explore and get-started pages of the local development guide.

## Signature / Usage

### Set up local development

Setup needs both "Before you begin" and "Install VS Code and the Cloud Code extension". For API proxy development (including creating an API proxy from an OpenAPI spec) also create an Apigee workspace, install the Apigee Emulator and add an emulator container.

1. Install VS Code and the Cloud Code extension. Install Docker as part of the process if you plan to manage API proxies locally.
2. (Recommended) Enable automatic updates: in **Settings**, search for **Extensions: Auto Update**.
3. Restart VS Code.
4. Create an Apigee workspace, install the Apigee Emulator and add a container (see `manage-apigee-workspace.md` and `manage-apigee-emulator.md`).

### Open Apigee in Cloud Code

Click the Cloud Code icon in the Activity Bar and select the Apigee section, or select **View > Command Palette** and **View: Show Cloud Code - Apigee**. The Apigee section lets you manage the workspace, design and manage APIs, develop API proxies and shared flows, attach policies, manage resources, configure and deploy environments, build and export test resources, and install and manage emulators. If API hub is provisioned you can also view, edit and create OpenAPI specs, test them with a mock server and publish them to API hub.

### First API proxy tutorial

The guided tutorial has eight steps: create an Apigee workspace; create an API proxy connected to a mock target endpoint; configure and deploy an environment; test your API (test resources and an API key); change the target endpoint so the proxy returns XML; attach a policy that converts the XML response to JSON; deploy to an Apigee environment; promote an archive to production. The last two steps are covered by `tutorial-deploy-apigee.md` and `tutorial-promote.md`.

### Deploy an archive

```bash
gcloud beta apigee archives deploy --environment=dev --labels=release=052021
```

## Options / Props

### Prerequisites

| Item | Requirement |
|------|-------------|
| Google Cloud project | Provisioned for Apigee, to create an Apigee local workspace where you develop and test API proxies. |
| Apigee API hub | Recommended. Allows access to and editing of APIs across your ecosystem from Cloud Code. Required to create a remote mock server for testing API specs. A project without API hub can be associated with another project that has API hub enabled. |
| VS Code | Familiarity with VS Code settings and extension installation. |
| Docker | Install when you plan to manage API proxies in your local environment. |

### Required roles to use API hub with Apigee local development

| Task | Required role(s) |
|------|------------------|
| View and edit API hub APIs | Cloud API Hub Admin or Cloud API Hub Editor |
| Publish APIs to API hub | Cloud API Hub Admin or Cloud API Hub Editor |
| Set up and manage a remote mock server | Artifact Registry Administrator, Cloud Build Service Account, Cloud Run Admin, Service Usage Admin. The Google Cloud CLI must also be installed. |

## Notes

- Archive deployment is Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Source inconsistency: this page's source marks only "Archive deployment" as Preview; the API development lifecycle page (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/api-development-lifecycle, retrieved 2026-11-30) says "This is a limited **preview release** of local development using Apigee in Visual Studio Code (VS Code)." See [api-development-lifecycle.md](https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/api-development-lifecycle).
- To support local development you must enable archive deployment for an environment in your Apigee organization. When you enable it you are prevented from performing certain actions within the environment to prevent conflicts with local development (see "Summary of prevented actions with archive deployment" in the environments overview).
- Benefits listed by the source: quick build and test iterations without impact on dependent applications; access and manage APIs in your API hub catalog, including publishing new APIs; repeatable unit tests; identify the set of changes deployed in a release; track who changed a deployment.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/tutorial-deploy-apigee (`gcloud beta apigee archives deploy` is a beta command; `--environment` and `--labels` exist in the gcloud 593.0.0 beta help).
- The source also shows the Console / UI click-paths for installing the extension and opening the Apigee section.
- Distance line: Apigee API hub itself is covered by `gcp-api-management`; Cloud Run and Artifact Registry used by remote mock servers are covered by `gcp-run` and `gcp-devops`; general IAM roles by `gcp-foundation`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/setup (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/explore (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/get-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-apigee-workspace.md](./manage-apigee-workspace.md)
- [manage-apigee-emulator.md](./manage-apigee-emulator.md)
- [develop-design-edit-apis.md](./develop-design-edit-apis.md)
- [tutorial-deploy-apigee.md](./tutorial-deploy-apigee.md)
- [tutorial-promote.md](./tutorial-promote.md)
