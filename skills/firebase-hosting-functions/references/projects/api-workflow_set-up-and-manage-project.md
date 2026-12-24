---
source: https://firebase.google.com/docs/projects/api/workflow_set-up-and-manage-project
---

# Set up and manage a project with the REST API

Use the Firebase Management REST API to add Firebase to a Google Cloud project, register a web app, get its configuration, and link Google Analytics.

## Signature / Usage

### Before you begin

Enable the [Firebase Management API](https://console.cloud.google.com/apis/library/firebase.googleapis.com) in the project. Outside Google Cloud, point Application Default Credentials to a service account key that is outside the repository:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account-file.json"
```

### Client with token, error check, and operation polling

Corrected: the official examples call the async function `getAccessToken()` without `await`, mix `require('node-fetch')` with `import`, and do not check the HTTP status. Adapted (not in the official docs): one helper with the built-in `fetch` of Node.js replaces the repeated code.

```javascript
import { applicationDefault } from "firebase-admin/app";

const API = "https://firebase.googleapis.com/v1beta1";
const credential = applicationDefault();

async function getAccessToken() {
  const accessToken = await credential.getAccessToken();
  return accessToken.access_token;
}

async function callApi(path, { method = "GET", body } = {}) {
  const headers = { Authorization: "Bearer " + (await getAccessToken()) };
  if (body) headers["Content-Type"] = "application/json";
  const response = await fetch(`${API}/${path}`, {
    method,
    headers,
    body: body && JSON.stringify(body),
    signal: AbortSignal.timeout(30_000),
  });
  if (!response.ok) {
    throw new Error(`${method} ${path} failed: ${response.status} ${await response.text()}`);
  }
  return response.json();
}

async function waitForOperation(operation, timeoutMs = 5 * 60_000) {
  const deadline = Date.now() + timeoutMs;
  let current = operation;
  while (!current.done) {
    if (Date.now() > deadline) throw new Error(`Timed out waiting for ${operation.name}`);
    await new Promise((resolve) => setTimeout(resolve, 2_000));
    current = await callApi(operation.name); // operations/...
  }
  if (current.error) throw new Error(`${current.error.code}: ${current.error.message}`);
  return current.response;
}
```

### List the projects that can add Firebase

```javascript
async function listAvailableProjects() {
  const projects = [];
  let pageToken = "";
  do {
    const query = pageToken ? `?pageToken=${encodeURIComponent(pageToken)}` : "";
    const page = await callApi(`availableProjects${query}`);
    projects.push(...(page.projectInfo ?? [])); // missing if there are no projects
    pageToken = page.nextPageToken ?? "";
  } while (pageToken);
  return projects; // [{ project: "projects/first-cloud-project", displayName: "..." }]
}
```

### Add Firebase, register a web app, get its configuration

> [!CAUTION]
> Adding Firebase [cannot be undone](./use-firebase-with-existing-cloud-project.md). Pass a project ID that a person has checked, not the first entry of the list.

```javascript
async function addFirebase(projectId) {
  const id = encodeURIComponent(projectId);
  return waitForOperation(await callApi(`projects/${id}:addFirebase`, { method: "POST" }));
}

async function addWebApp(projectId, displayName) {
  const id = encodeURIComponent(projectId);
  const operation = await callApi(`projects/${id}/webApps`, {
    method: "POST",
    body: { displayName },
  });
  const app = await waitForOperation(operation);
  return callApi(`${app.name}/config`); // WebAppConfig
}
```

### Link Google Analytics

Corrected: the official response example has `"none": true`. The field of an operation is `done`.

```javascript
async function addGoogleAnalytics(projectId, analyticsAccountId) {
  const id = encodeURIComponent(projectId);
  const operation = await callApi(`projects/${id}:addGoogleAnalytics`, {
    method: "POST",
    body: { analyticsAccountId },
  });
  return waitForOperation(operation); // AnalyticsDetails
}
```

## Options / Props

| Method | Request | Body | Access |
| --- | --- | --- | --- |
| `availableProjects.list` | `GET /v1beta1/availableProjects` | None | Viewer |
| `projects.addFirebase` | `POST /v1beta1/projects/{id}:addFirebase` | None | Editor, Owner, or the [four permissions](./iam-permissions.md) |
| `operations.get` | `GET /v1beta1/operations/{id}` | None | Same caller |
| `projects.webApps.create` | `POST /v1beta1/projects/{id}/webApps` | `displayName` | Editor or Owner |
| `projects.webApps.getConfig` | `GET /v1beta1/projects/{id}/webApps/{appId}/config` | None | Editor or Owner |
| `projects.addGoogleAnalytics` | `POST /v1beta1/projects/{id}:addGoogleAnalytics` | `analyticsAccountId` or `analyticsPropertyId` | Owner |

## Notes

- `addFirebase`, `webApps.create`, and `addGoogleAnalytics` return an `Operation`. Wait until `done` is `true`, then read `response` or `error`. A completed operation is deleted automatically.
- After a timeout, do not simply call `webApps.create` again, because the first call may have created the app. List the apps first.
- `analyticsAccountId` creates a new Analytics property in the account. `analyticsPropertyId` links an existing property.
- Do not set `appUrls` for a web app. Firebase fills it when you associate the app with a Hosting site.
- After you link Analytics, get the configuration of existing web apps again. It has the new field `measurementId`.
- If you have not accepted the Firebase Terms of Service, `addFirebase` fails with `403`. You can accept them only in the console.
- The official page also registers iOS and Android apps with `iosApps` and `androidApps`. They are out of scope here.
- Source: https://firebase.google.com/docs/projects/api/workflow_set-up-and-manage-project (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Use Firebase with an existing Google Cloud project](./use-firebase-with-existing-cloud-project.md)
- [Deploy to Hosting with the REST API](../hosting/api-deploy.md)
