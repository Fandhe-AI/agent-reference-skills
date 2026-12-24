---
source:
  - https://composer.googleapis.com/$discovery/rest?version=v1
  - https://composer.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Composer API REST API (composer)

## Signature / Usage

Base URL: `https://composer.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `composer.projects.locations.environments.checkUpgrade`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+environment}:checkUpgrade`
- Check if an upgrade operation on the environment will succeed. In case of problems detailed info can be found in the returned Operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `CheckUpgradeRequest`; Response: `Operation`

### `composer.projects.locations.environments.create`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+parent}/environments`
- Create a new environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: [`Environment`](../../rest-schemas/composer/composer.md#environment) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `composer.projects.locations.environments.databaseFailover`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+environment}:databaseFailover`
- Triggers database failover (only for highly resilient environments).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `DatabaseFailoverRequest`; Response: `Operation`

### `composer.projects.locations.environments.delete`

- Versions: v1, v1beta1
- `DELETE https://composer.googleapis.com/v1/{+name}`
- Delete an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: —; Response: `Operation`

### `composer.projects.locations.environments.executeAirflowCommand`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+environment}:executeAirflowCommand`
- Executes Airflow CLI command.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `ExecuteAirflowCommandRequest`; Response: `ExecuteAirflowCommandResponse`

### `composer.projects.locations.environments.fetchDatabaseProperties`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+environment}:fetchDatabaseProperties`
- Fetches database properties.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: `FetchDatabasePropertiesResponse`

### `composer.projects.locations.environments.get`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+name}`
- Get an existing environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: [`Environment`](../../rest-schemas/composer/composer.md#environment) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `composer.projects.locations.environments.hibernate`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+name}:hibernate`
- Hibernates (pauses) a running environment. It requests the environment to switch to the `HIBERNATED` state, keeping its data and minimizing cost, but not running any DAGs. This method is supported for Cloud Composer environments in development mode in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `HibernateEnvironmentRequest`; Response: `Operation`

### `composer.projects.locations.environments.list`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+parent}/environments`
- List environments.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: [`ListEnvironmentsResponse`](../../rest-schemas/composer/composer.md#listenvironmentsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `composer.projects.locations.environments.loadSnapshot`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+environment}:loadSnapshot`
- Loads a snapshot of a Cloud Composer environment. As a result of this operation, a snapshot of environment's specified in LoadSnapshotRequest is loaded into the environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `LoadSnapshotRequest`; Response: `Operation`

### `composer.projects.locations.environments.patch`

- Versions: v1, v1beta1
- `PATCH https://composer.googleapis.com/v1/{+name}`
- Update an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: [`Environment`](../../rest-schemas/composer/composer.md#environment) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `composer.projects.locations.environments.pollAirflowCommand`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+environment}:pollAirflowCommand`
- Polls Airflow CLI command execution and fetches logs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: `PollAirflowCommandRequest`; Response: `PollAirflowCommandResponse`

### `composer.projects.locations.environments.restartWebServer`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+name}:restartWebServer`
- Restart Airflow web server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `RestartWebServerRequest`; Response: `Operation`

### `composer.projects.locations.environments.resume`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+name}:resume`
- Resumes (unpauses) a hibernated environment. It requests the environment to switch to the `RUNNING` state, so that it is ready to use and run DAGs. This method is supported for Cloud Composer environments in development mode in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `ResumeEnvironmentRequest`; Response: `Operation`

### `composer.projects.locations.environments.saveSnapshot`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+environment}:saveSnapshot`
- Creates a snapshots of a Cloud Composer environment. As a result of this operation, snapshot of environment's state is stored in a location specified in the SaveSnapshotRequest.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `SaveSnapshotRequest`; Response: `Operation`

### `composer.projects.locations.environments.stopAirflowCommand`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+environment}:stopAirflowCommand`
- Stops Airflow CLI command execution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `StopAirflowCommandRequest`; Response: `StopAirflowCommandResponse`

### `composer.projects.locations.environments.userWorkloadsConfigMaps.create`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+parent}/userWorkloadsConfigMaps`
- Creates a user workloads ConfigMap. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `UserWorkloadsConfigMap`; Response: `UserWorkloadsConfigMap`

### `composer.projects.locations.environments.userWorkloadsConfigMaps.delete`

- Versions: v1, v1beta1
- `DELETE https://composer.googleapis.com/v1/{+name}`
- Deletes a user workloads ConfigMap. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: —; Response: `Empty`

### `composer.projects.locations.environments.userWorkloadsConfigMaps.get`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+name}`
- Gets an existing user workloads ConfigMap. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: `UserWorkloadsConfigMap`

### `composer.projects.locations.environments.userWorkloadsConfigMaps.list`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+parent}/userWorkloadsConfigMaps`
- Lists user workloads ConfigMaps. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: `ListUserWorkloadsConfigMapsResponse`

### `composer.projects.locations.environments.userWorkloadsConfigMaps.update`

- Versions: v1, v1beta1
- `PUT https://composer.googleapis.com/v1/{+name}`
- Updates a user workloads ConfigMap. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: `UserWorkloadsConfigMap`; Response: `UserWorkloadsConfigMap`

### `composer.projects.locations.environments.userWorkloadsSecrets.create`

- Versions: v1, v1beta1
- `POST https://composer.googleapis.com/v1/{+parent}/userWorkloadsSecrets`
- Creates a user workloads Secret. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: [`UserWorkloadsSecret` (v1)](../../rest-schemas/composer/composer.md#userworkloadssecret), [`UserWorkloadsSecret` (v1beta1)](../../rest-schemas/composer/composer.md#userworkloadssecret-v1beta1); Response: [`UserWorkloadsSecret` (v1)](../../rest-schemas/composer/composer.md#userworkloadssecret), [`UserWorkloadsSecret` (v1beta1)](../../rest-schemas/composer/composer.md#userworkloadssecret-v1beta1)
- Request body fields that not every version has (Discovery documents): `type` (v1beta1 only). Send only the fields of the version you call.

### `composer.projects.locations.environments.userWorkloadsSecrets.delete`

- Versions: v1, v1beta1
- `DELETE https://composer.googleapis.com/v1/{+name}`
- Deletes a user workloads Secret. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: —; Response: `Empty`

### `composer.projects.locations.environments.userWorkloadsSecrets.get`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+name}`
- Gets an existing user workloads Secret. Values of the "data" field in the response are cleared. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: [`UserWorkloadsSecret` (v1)](../../rest-schemas/composer/composer.md#userworkloadssecret), [`UserWorkloadsSecret` (v1beta1)](../../rest-schemas/composer/composer.md#userworkloadssecret-v1beta1)

### `composer.projects.locations.environments.userWorkloadsSecrets.list`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+parent}/userWorkloadsSecrets`
- Lists user workloads Secrets. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: [`ListUserWorkloadsSecretsResponse`](../../rest-schemas/composer/composer.md#listuserworkloadssecretsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `composer.projects.locations.environments.userWorkloadsSecrets.update`

- Versions: v1, v1beta1
- `PUT https://composer.googleapis.com/v1/{+name}`
- Updates a user workloads Secret. This method is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: [`UserWorkloadsSecret` (v1)](../../rest-schemas/composer/composer.md#userworkloadssecret), [`UserWorkloadsSecret` (v1beta1)](../../rest-schemas/composer/composer.md#userworkloadssecret-v1beta1); Response: [`UserWorkloadsSecret` (v1)](../../rest-schemas/composer/composer.md#userworkloadssecret), [`UserWorkloadsSecret` (v1beta1)](../../rest-schemas/composer/composer.md#userworkloadssecret-v1beta1)
- Request body fields that not every version has (Discovery documents): `type` (v1beta1 only). Send only the fields of the version you call.

### `composer.projects.locations.environments.workloads.list`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+parent}/workloads`
- Lists workloads in a Cloud Composer environment. Workload is a unit that runs a single Composer component. This method is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: [`ListWorkloadsResponse`](../../rest-schemas/composer/composer.md#listworkloadsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `composer.projects.locations.imageVersions.list`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+parent}/imageVersions`
- List ImageVersions for provided location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: `ListImageVersionsResponse`

### `composer.projects.locations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://composer.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`
- Request: —; Response: `Empty`

### `composer.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: `Operation`

### `composer.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://composer.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudcomposer`, `https://www.googleapis.com/auth/cloudcomposer.readonly`
- Request: —; Response: `ListOperationsResponse`

### Example request

Generated from the Discovery entry of `composer.projects.locations.environments.fetchDatabaseProperties` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/environments/ENVIRONMENT:fetchDatabaseProperties HTTP/1.1
Host: composer.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `composer.projects.locations.environments.checkUpgrade` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | Required. The resource name of the environment to check upgrade for, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The parent must be of the form "projects/{projectId}/locations/{locationId}". |

### `composer.projects.locations.environments.databaseFailover` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | Target environment: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The environment to delete, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}`. |

### `composer.projects.locations.environments.executeAirflowCommand` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | The resource name of the environment in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}". |

### `composer.projects.locations.environments.fetchDatabaseProperties` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | Required. The resource name of the environment, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the environment to get, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}`. |

### `composer.projects.locations.environments.hibernate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the environment to hibernate, in the form: "projects/{project}/locations/{location}/environments/{environment}" |

### `composer.projects.locations.environments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | List environments in the given project and location, in the form: "projects/{projectId}/locations/{locationId}" |
| `pageSize` | query | integer (int32) | no | The maximum number of environments to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListEnvironmentsResponse`); pass its value as `pageToken`. |

### `composer.projects.locations.environments.loadSnapshot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | The resource name of the target environment in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The relative resource name of the environment to update, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A comma-separated list of paths, relative to `Environment`, of fields to update. For example, to set the version of scikit-learn to install in the environment to 0.19.0 and to remove an existing installation of numpy, the `updateMask` parameter would include the following two `paths` values: "config.softwareConfig.pypiPackages.scikit-learn" and "config.softwareConfig.pypiPackages.numpy". The included patch environment would specify the scikit-learn version as follows: { "config":{ "softwareConfig":{ "pypiPackages":{ "scikit-learn":"==0.19.0" } } } } Note that in the above example, any existing PyPI packages other than scikit-learn and numpy will be unaffected. Only one update type may be included in a single request's `updateMask`. For example, one cannot update both the PyPI packages and labels in the same request. However, it is possible to update multiple members of a map field simultaneously in the same request. For example, to set the labels "label1" and "label2" while clearing "label3" (assuming it already exists), one can provide the paths "labels.label1", "labels.label2", and "labels.label3" and populate the patch environment as follows: { "labels":{ "label1":"new-label1-value" "label2":"new-label2-value" } } Note that in the above example, any existing labels that are not included in the `updateMask` will be unaffected. It is also possible to replace an entire map field by providing the map field's path in the `updateMask`. The new value of the field will be that which is provided in the patch environment. For example, to delete all pre-existing user-specified PyPI packages and install botocore at version 1.7.14, the `updateMask` would contain the path "config.softwareConfig.pypiPackages", and the patch environment would be the following: { "config":{ "softwareConfig":{ "pypiPackages":{ "botocore":"==1.7.14" } } } } \*\*Note:\*\* Only the following fields can be updated: \* `config.softwareConfig.pypiPackages` \* Replace all custom custom PyPI packages. If a replacement package map is not included in `environment`, all custom PyPI packages are cleared. It is an error to provide both this mask and a mask specifying an individual package. \* `config.softwareConfig.pypiPackages.`packagename \* Update the custom PyPI package \*packagename\*, preserving other packages. To delete the package, include it in `updateMask`, and omit the mapping for it in `environment.config.softwareConfig.pypiPackages`. It is an error to provide both a mask of this form and the `config.softwareConfig.pypiPackages` mask. \* `labels` \* Replace all environment labels. If a replacement labels map is not included in `environment`, all labels are cleared. It is an error to provide both this mask and a mask specifying one or more individual labels. \* `labels.`labelName \* Set the label named \*labelName\*, while preserving other labels. To delete the label, include it in `updateMask` and omit its mapping in `environment.labels`. It is an error to provide both a mask of this form and the `labels` mask. \* `config.nodeCount` \* Horizontally scale the number of nodes in the environment. An integer greater than or equal to 3 must be provided in the `config.nodeCount` field. Supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. \* `config.webServerNetworkAccessControl` \* Replace the environment's current `WebServerNetworkAccessControl`. \* `config.softwareConfig.airflowConfigOverrides` \* Replace all Apache Airflow config overrides. If a replacement config overrides map is not included in `environment`, all config overrides are cleared. It is an error to provide both this mask and a mask specifying one or more individual config overrides. \* `config.softwareConfig.airflowConfigOverrides.`section-name \* Override the Apache Airflow config property \*name\* in the section named \*section\*, preserving other properties. To delete the property override, include it in `updateMask` and omit its mapping in `environment.config.softwareConfig.airflowConfigOverrides`. It is an error to provide both a mask of this form and the `config.softwareConfig.airflowConfigOverrides` mask. \* `config.softwareConfig.envVariables` \* Replace all environment variables. If a replacement environment variable map is not included in `environment`, all custom environment variables are cleared. \* `config.softwareConfig.schedulerCount` \* Horizontally scale the number of schedulers in Airflow. A positive integer not greater than the number of nodes must be provided in the `config.softwareConfig.schedulerCount` field. Supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-2.\*.\*. \* `config.databaseConfig.machineType` \* Cloud SQL machine type used by Airflow database. It has to be one of: db-n1-standard-2, db-n1-standard-4, db-n1-standard-8 or db-n1-standard-16. Supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. \* `config.webServerConfig.machineType` \* Machine type on which Airflow web server is running. It has to be one of: composer-n1-webserver-2, composer-n1-webserver-4 or composer-n1-webserver-8. Supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |

### `composer.projects.locations.environments.pollAirflowCommand` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | The resource name of the environment in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.restartWebServer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the environment to restart the web server for, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the environment to resume, in the form: "projects/{project}/locations/{location}/environments/{environment}" |

### `composer.projects.locations.environments.saveSnapshot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | The resource name of the source environment in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.stopAirflowCommand` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | The resource name of the environment in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}". |

### `composer.projects.locations.environments.userWorkloadsConfigMaps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The environment name to create a ConfigMap for, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.userWorkloadsConfigMaps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The ConfigMap to delete, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsConfigMaps/{userWorkloadsConfigMapId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}/userWorkloadsConfigMaps/{userWorkloadsConfigMapsId}`. |

### `composer.projects.locations.environments.userWorkloadsConfigMaps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ConfigMap to get, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsConfigMaps/{userWorkloadsConfigMapId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}/userWorkloadsConfigMaps/{userWorkloadsConfigMapsId}`. |

### `composer.projects.locations.environments.userWorkloadsConfigMaps.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. List ConfigMaps in the given environment, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of ConfigMaps to return. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListUserWorkloadsConfigMapsResponse`); pass its value as `pageToken`. |

### `composer.projects.locations.environments.userWorkloadsConfigMaps.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the ConfigMap, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsConfigMaps/{userWorkloadsConfigMapId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}/userWorkloadsConfigMaps/{userWorkloadsConfigMapsId}`. |

### `composer.projects.locations.environments.userWorkloadsSecrets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The environment name to create a Secret for, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |

### `composer.projects.locations.environments.userWorkloadsSecrets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Secret to delete, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsSecrets/{userWorkloadsSecretId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}/userWorkloadsSecrets/{userWorkloadsSecretsId}`. |

### `composer.projects.locations.environments.userWorkloadsSecrets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Secret to get, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsSecrets/{userWorkloadsSecretId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}/userWorkloadsSecrets/{userWorkloadsSecretsId}`. |

### `composer.projects.locations.environments.userWorkloadsSecrets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. List Secrets in the given environment, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of Secrets to return. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListUserWorkloadsSecretsResponse`); pass its value as `pageToken`. |

### `composer.projects.locations.environments.userWorkloadsSecrets.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Secret, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsSecrets/{userWorkloadsSecretId}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/environments/{environmentsId}/userWorkloadsSecrets/{userWorkloadsSecretsId}`. |

### `composer.projects.locations.environments.workloads.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The environment name to get workloads for, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" |
| `filter` | query | string | no | Optional. The list filter. Currently only supports equality on the type field. The value of a field specified in the filter expression must be one ComposerWorkloadType enum option. It's possible to get multiple types using "OR" operator, e.g.: "type=SCHEDULER OR type=CELERY_WORKER". If not specified, all items are returned. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of environments to return. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListWorkloadsResponse`); pass its value as `pageToken`. |

### `composer.projects.locations.imageVersions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | List ImageVersions in the given project and location, in the form: "projects/{projectId}/locations/{locationId}" |
| `includePastReleases` | query | boolean | no | Whether or not image versions from old releases should be included. |
| `pageSize` | query | integer (int32) | no | The maximum number of image_versions to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListImageVersionsResponse`); pass its value as `pageToken`. |

### `composer.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `composer.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `composer.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `composer` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/composer.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261129) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/composer.v1.json, v1beta1 (revision 20261129) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/composer.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/composer/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`composer` v1 revision 20261129, v1beta1 revision 20261129) each list 91 endpoints of the form `https://composer.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8` and `https://LOCATION-composer.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://composer.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://composer.africa-south1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): the Managed Service for Apache Airflow documentation says "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." and "On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; the successor is Managed Airflow (Gen 3) (formerly Cloud Composer 3), or a later Managed Airflow (Gen 2) version.
- Source: https://composer.googleapis.com/$discovery/rest?version=v1, https://composer.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
