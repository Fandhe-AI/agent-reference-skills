---
source: https://firebase.google.com/docs/remote-config/automate-rc
---

# Modify Remote Config programmatically

Read, validate, publish, and roll back Remote Config templates with the Admin SDK for Node.js, the REST API, or the Firebase CLI.

## Signature / Usage

### Admin SDK for Node.js

Adapted (not in the official docs): the examples use the modular API, because `firebase-admin` 14 has no `admin.remoteConfig()` or `admin.credential` namespace. Errors reach the caller instead of being logged and dropped.

```javascript
const fs = require('node:fs');
const { initializeApp } = require('firebase-admin/app');
const { getRemoteConfig } = require('firebase-admin/remote-config');

initializeApp();

// Get the current template and save it together with its ETag
async function getTemplate() {
  const template = await getRemoteConfig().getTemplate();
  console.log('ETag from server: ' + template.etag);
  fs.writeFileSync('config.json', JSON.stringify(template));
  return template;
}
```

Add a parameter to a group.

Adapted (not in the official docs): the group is created if it does not exist.

```javascript
function addParameterToGroup(template) {
  template.parameterGroups['new_menu'] ??= { description: 'New menu', parameters: {} };
  template.parameterGroups['new_menu'].parameters ??= {};
  template.parameterGroups['new_menu'].parameters['spring_season'] = {
    defaultValue: {
      useInAppDefault: true
    },
    description: 'spring season menu visibility.',
  };
}
```

Add a condition.

Adapted (not in the official docs): the country code for the United Kingdom is `gb`.

```javascript
function addNewCondition(template) {
  template.conditions.push({
    name: 'android_en',
    expression: 'device.os == \'android\' && device.country in [\'us\', \'gb\']',
    tagColor: 'BLUE',
  });
}
```

Validate and publish the edited file.

Adapted (not in the official docs): validation and publishing are combined, so an invalid template is never published.

```javascript
async function publishTemplate() {
  const config = getRemoteConfig();
  const template = config.createTemplateFromJSON(
      fs.readFileSync('config.json', 'utf8'));

  // Rejects if the template is invalid
  await config.validateTemplate(template);

  const updatedTemplate = await config.publishTemplate(template);
  console.log('Template has been published');
  console.log('ETag from server: ' + updatedTemplate.etag);
}
```

Get an access token for the REST API.

Adapted (not in the official docs): modular import, and a failure rejects instead of resolving to `undefined`.

```javascript
const { applicationDefault } = require('firebase-admin/app');

async function getAccessToken() {
  const accessToken = await applicationDefault().getAccessToken();
  return accessToken.access_token;
}
```

Point Application Default Credentials to a service account key file, if you are outside Google Cloud:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="KEY_FILE_PATH"
```

### REST API

Get the template. The body goes to `filename`, the headers with the ETag to `headers`.

Adapted (not in the official docs): HTTP errors make the command fail, so that an error body is not saved as the template.

```bash
curl --fail --compressed -D headers -H "Authorization: Bearer token" -X GET https://firebaseremoteconfig.googleapis.com/v1/projects/my-project-id/remoteConfig -o filename
```

Validate without publishing.

Adapted (not in the official docs): the publish command with the documented `validate_only` parameter, a quoted URL, saved headers, and a failing exit code for HTTP errors.

```bash
curl --fail-with-body --compressed -D headers -H "Content-Type: application/json; UTF8" -H "If-Match: last-returned-etag" -H "Authorization: Bearer token" -X PUT "https://firebaseremoteconfig.googleapis.com/v1/projects/my-project-id/remoteConfig?validate_only=true" -d @filename
```

Publish. This replaces the entire template.

Adapted (not in the official docs): HTTP errors make the command fail, so that a rejected template is noticed.

```bash
curl --fail-with-body --compressed -H "Content-Type: application/json; UTF8" -H "If-Match: last-returned-etag" -H "Authorization: Bearer token" -X PUT https://firebaseremoteconfig.googleapis.com/v1/projects/my-project-id/remoteConfig -d @filename
```

Template JSON with conditions.

Adapted (not in the official docs): the last description is on one line, because a JSON string cannot contain a line break, and the country code is `gb`.

```json
{
  "conditions": [{
    "name": "android_english",
    "expression": "device.os == 'android' && device.country in ['us', 'gb']",
    "tagColor": "BLUE"
  }, {
    "name": "tenPercent",
    "expression": "percent <= 10",
    "tagColor": "BROWN"
  }],
  "parameters": {
    "welcome_message": {
      "defaultValue": {
        "value": "Welcome to this sample app"
      },
      "conditionalValues": {
        "tenPercent": {
          "value": "Welcome to this new sample app"
        }
      },
      "description": "The sample app's welcome message"
    },
    "welcome_message_caps": {
      "defaultValue": {
        "value": "false"
      },
      "conditionalValues": {
        "android_english": {
          "value": "true"
        }
      },
      "description": "Whether the welcome message should be displayed in all capital letters."
    }
  }
}
```

### Firebase CLI

```bash
firebase login
firebase use PROJECT_ID
```

Templates and versions:

```bash
firebase remoteconfig:versions:list --limit 5
firebase remoteconfig:get
firebase remoteconfig:get -v 12 -o remote_config_v12.json
firebase remoteconfig:rollback
```

Experiments and rollouts:

```bash
firebase remoteconfig:experiments:list
firebase remoteconfig:experiments:get exp_promo_discount_2026
firebase remoteconfig:rollouts:list
firebase remoteconfig:rollouts:get rollout_new_checkout_flow
```

Delete an experiment or a rollout. The CLI asks for confirmation, and the deletion cannot be undone:

```bash
firebase remoteconfig:experiments:delete EXPERIMENT_ID
firebase remoteconfig:rollouts:delete ROLLOUT_ID
```

## Options / Props

| Admin SDK method | Description |
| --- | --- |
| `getTemplate()` / `getTemplateAtVersion(n)` | Active template, or a stored version |
| `createTemplateFromJSON(json)` | Builds a template from a JSON string; the JSON must contain a non-empty `etag` |
| `validateTemplate(template)` | Resolves with the template if it is valid, rejects otherwise |
| `publishTemplate(template, { force })` | Publishes. `force: true` skips the ETag check |
| `listVersions(options)` | `pageSize` (1 to 300), `pageToken`, `endVersionNumber`, `startTime`, `endTime` |
| `rollback(n)` | Publishes a stored version again, as a forced update |

| CLI option | Description |
| --- | --- |
| `versions:list --limit N` | Default 10; `0` returns all stored versions |
| `get -v, --version-number N` | Version to get; default is the active one |
| `get -o, --output FILENAME` | Writes the template JSON to a file |
| `rollback -v, --version-number N` | Target version; default is the current version minus 1 |
| `rollback --force` | Rolls back without the confirmation prompt |
| `experiments:list`, `rollouts:list` | `--filter`, `--pageSize` (default 10), `--pageToken` |

| HTTP status | Meaning |
| --- | --- |
| 200 | Updated |
| 400 | Validation error, or a `PUT` without `If-Match`. The page also names a version mismatch here |
| 401 | No access token, or the Remote Config API is not enabled |
| 403 | Wrong access token |
| 409 | Version mismatch: get a fresh template and ETag, reapply the change, and publish again |
| 500 | Internal error; contact support |

| Task | IAM role |
| --- | --- |
| Get, publish, roll back templates; manage rollouts | Firebase Remote Config Admin (`roles/cloudconfig.admin`) |
| View templates and rollouts | Firebase Remote Config Viewer (`roles/cloudconfig.viewer`) |
| Manage experiments | Firebase A/B Testing Admin (`roles/firebaseabt.admin`) |
| View experiments | Firebase A/B Testing Viewer (`roles/firebaseabt.viewer`) |

## Notes

- Publishing replaces the whole template and reaches apps immediately. Parameters missing from the JSON are deleted. Always start from the latest template, change it, validate it, then publish.
- Preserve `experimentValue`, `rolloutValue`, and `personalizationValue`. If they are omitted or overwritten with plain values, a running experiment or rollout stops and a personalization is deleted. The Admin SDK for Node.js preserves them from version 13.9.0.
- Experiments, rollouts, and personalizations cannot be published to another project; delete them from the template first. App IDs and audiences used in conditions must exist in the target project, and conditions that rely on Analytics need Analytics there.
- The ETag prevents overlapping updates. `If-Match: *` and `force: true` bypass it and can lose the changes of other clients or console users; the official page advises against them.
- Send `Accept-Encoding: gzip` (`curl --compressed`), otherwise the ETag may be missing from the response.
- A successful validation returns status 200 and an ETag with the suffix `-0`. For the following publish use the original ETag; the Admin SDK restores it for you.
- A file saved from `JSON.stringify(template)` contains the ETag. The CLI and REST output does not, so `createTemplateFromJSON()` rejects those files until you add an `etag` field.
- The order of conditions decides which value applies. A condition added with `push()` has the lowest priority. Check the result in the console.
- Values are strings: write booleans as `"true"` and `"false"`. Descriptions are for developers and are not shown in the app.
- `initializeApp()` without arguments uses Application Default Credentials and reads options from `FIREBASE_CONFIG`: a JSON object, or the name of a JSON file.
- Keep key files out of source control. The official page recommends the environment variable over a path in code.
- Updating audience or user property conditions with REST also needs the permission `firebaseanalytics.resources.googleAnalyticsReadAndAnalyze`.
- Official text corrections: the CLI option is `--version-number` (`firebase-tools` 16.0.1), not `--version_number`; the page describes 401 as an authorization and 403 as an authentication error, which is the wrong way round; it gives 2,000 parameter keys as the limit, while [Quotas and limits](./quotas-limits.md) says 3,000 per template type.
- `--fail-with-body` prints the error response and ends with a non-zero exit code. It needs curl 7.76.0 or later.
- `validate_only` is the documented spelling, also used by the Admin SDK; the REST definition names the parameter `validateOnly`.
- Omitted: Java, Python, Go, and C# examples, and the raw HTTP requests, which repeat the `curl` commands.
- Source: https://firebase.google.com/docs/remote-config/automate-rc (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Templates and versioning](./templates.md)
- [Condition reference](./condition-reference.md)
- [Trigger a function on template changes](./extend-with-functions.md)
- [Rollouts](./rollouts.md)
