---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/tutorial-deploy-apigee
---

# Tutorial step 7: deploy an archive to an Apigee environment

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). After local development and testing in VS Code you deploy your API as an archive to an Apigee environment. You create an environment that supports archive deployment, deploy an archive of your API proxy configuration to it, and test the API with an API key.

## Signature / Usage

### Create and attach the environment

Before you begin, install the Google Cloud SDK and the `gcloud beta apigee` component. Then:

1. Create a new **dev** environment in your Apigee organization with **Archive** as the deployment type (UI or the `organizations.environments.create` API).
2. Attach the environment to a runtime instance with the Instances attachment API. This triggers a long-running operation; make sure the attachment completed before continuing.
3. Create an environment group if you do not have one, using the Create environment groups API. Check the status with a request like the following:

Adapted (not in the official docs): the URL is changed from `/environments/ENVIRONMENT_NAME` to `/envgroups/ENVIRONMENT_GROUP_NAME`, so the request gets the environment group (`organizations.envgroups.get`) instead of the environment.

```bash
curl -i -H "$AUTH" -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/envgroups/ENVIRONMENT_GROUP_NAME"
```

4. Attach the new environment to the environment group with the Environment group attachment API. This makes the proxies routable via the hostnames in the group and triggers a long-running operation that can take several minutes; wait a minute or two before the next step.

### Deploy the archive

In the Terminal tab navigate to the workspace directory (when you run `ls` it should contain the `src` folder):

```bash
cd myapigeeworkspace
```

```bash
gcloud beta apigee archives deploy --environment=dev --labels=release=052021
```

Example response:

```text
Using Apigee organization dev
Waiting for operation [b64c2665-b5ac-43cc-9e2d-232e8895c2ed] to complete...done
```

### Test the API

For the variables and API access setup see "Deploy a sample proxy". The first call fails because the proxy requires an API key:

Adapted (not in the official docs): the line continuation `/` was changed to `\` so the `-H` option belongs to the same command.

```bash
curl https://INTERNAL_LOAD_BALANCER_IP/helloworld \
  -H "Host: ENV_GROUP_HOSTNAME" 
```

```json
{"fault":{"faultstring":"Failed to resolve API Key variable request.queryparam.apikey",
  "detail":{"errorcode":"steps.oauth.v2.FailedToResolveAPIKey"}}}
```

### Obtain an API key and call again

Create an API product that includes `helloworld`, register a developer and an app, and copy the key. Then pass it in the `apikey` query parameter:

Adapted (not in the official docs): the docs' sample key value is replaced with the placeholder `API_KEY`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -v "https://${PUBLIC_FACING_IP}/helloworld?apikey=API_KEY"
```

The following response is returned:

```json
{
  "root": {
    "city": "San Jose",
    "firstName": "John",
    "lastName": "Doe",
    "state": "CA"
  }
}
```

## Options / Props

### API product, developer and app values used in the tutorial

| Resource | Field | Setting |
|----------|-------|---------|
| API product | Name / Display name | `myproduct` |
| API product | Environment | `dev` |
| API product | Access | `Public` |
| API product | Quota / Allowed OAuth scope | Leave blank |
| API product | Operation | Source API proxy `helloworld`; Path `/`; other fields default |
| Developer | First / Last name | `Alex` / `Hamilton` |
| Developer | Username / Email | `ahamilton` / `ahamilton@example.com` |
| App | Name / Display name | `myapp` |
| App | Developer | `ahamilton@example.com` |
| App | Expiry | `Never` |
| App | Product | `myproduct` (callback URL, notes and custom attributes left blank) |

## Notes

- Corrected from the official docs: `"https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/environments/ENVIRONMENT_NAME"` in the request that checks that the environment group was created. That URL gets an environment; the environment group is read with `GET v1/organizations/{organizationsId}/envgroups/{envgroupsId}` (Apigee v1 Discovery document, `organizations.envgroups.get`).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Corrected from the official docs: the original second command line reads `curl https://INTERNAL_LOAD_BALANCER_IP/helloworld /` followed by `-H "Host: ENV_GROUP_HOSTNAME"`; the `/` is not a line continuation, so the `-H` option would not belong to the `curl` command.
- Adapted from the official docs: the original last call reads `apikey=ZQA5euYtNeJ7ZCGCJMpvd6F2BZOmxOzY` (a sample key), replaced with the placeholder `API_KEY`.
- `gcloud beta apigee archives deploy` is a beta command; `--environment` and `--labels` exist in the gcloud 593.0.0 beta help.
- Permissive: the API product in the tutorial uses `Access` set to `Public`.
- Archive deployment is a Preview feature (see `overview.md`). The source shows the API product, developer and app creation as Google Cloud console steps; they are summarized in the table.
- Apigee environments, instances and environment groups created here keep running; try the steps in a disposable project first.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/tutorial-deploy-apigee (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [tutorial-promote.md](./tutorial-promote.md)
- [overview.md](./overview.md)
- [deploy-environment.md](./deploy-environment.md)
