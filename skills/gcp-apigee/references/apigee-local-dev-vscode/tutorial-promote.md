---
source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/tutorial-promote
---

# Tutorial step 8: promote an archive to production

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). In this step you promote an archive of your API proxy configuration to a production environment in your Apigee organization. Archive deployment is a Preview feature.

## Signature / Usage

### Create the prod environment in your organization

1. Create a new **prod** environment with **Archive** as the deployment type (UI or the `organizations.environments.create` API).
2. Attach the environment to a runtime instance with the Instances attachment API (a long-running operation; confirm it completed).
3. Create an environment group if you do not have one. Check its status with:

Adapted (not in the official docs): the URL is changed from `/environments/ENVIRONMENT_NAME` to `/envgroups/ENVIRONMENT_GROUP_NAME`, so the request gets the environment group (`organizations.envgroups.get`) instead of the environment.

```bash
curl -i -H "$AUTH" -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/envgroups/ENVIRONMENT_GROUP_NAME"
```

4. Attach the environment to the environment group (a long-running operation that can take several minutes; wait a minute or two).

### Create the prod environment locally

In Apigee in VS Code create an environment named `prod` under **environments**, then use the configure icon on its `deployments.json` and select the `helloworld` API proxy. The file now includes it:

```json
{
  "proxies": [
     "helloworld"
  ],
  "sharedflows": []
}
```

### Deploy the archive to prod

In the Terminal tab:

```bash
cd myapigeeworkspace
```

Adapted (not in the official docs): the label value `052021.1` is changed to `052021-1`, because gcloud rejects `.` in label values.

```bash
gcloud beta apigee archives deploy --environment=prod --labels=release=052021-1
```

Example response:

```text
Using Apigee organization dev
Waiting for operation [$OPERATION_ID] to complete...⠹
```

Check the operation, replacing `$OPERATION_ID` with the ID returned by the previous call:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta apigee operations describe "${OPERATION_ID}"
```

Example response (note that `state` is `IN_PROGRESS`):

```text
Using Apigee organization 'prod'
done: true
metadata:
  '@type': type.googleapis.com/google.cloud.apigee.v1.OperationMetadata
  operationType: INSERT
  state: IN_PROGRESS
  targetResourceName: uri
name: organizations/prod/operations/$OPERATION_ID
organization: prod
response:
  '@type': type.googleapis.com/google.cloud.apigee.v1.CanaryEvaluation
  control: 1-5-0-20210319-071117-ghq74
  endTime: '2021-03-20T06:15:44.329363950Z'
  metricLabels:
    env: test
    location: us-central1
  name: uri
  startTime: '2021-03-20T06:14:44.306534584Z'
  treatment: 1-5-0-20210319-190954-if0wk
  verdict: NONE
uuid: $OPERATION_ID
```

Repeat the check until `state` is `FINISHED`, which indicates the archive deployment is complete. Then list all archive deployments in the `prod` environment:

```bash
gcloud beta apigee archives list --environment=prod
```

Adapted (not in the official docs): the label in the example output is changed to `release=052021-1` to match the deploy command above.

```text
Using Apigee organization 'prod'
ARCHIVE ID                        ENVIRONMENT   DEPLOYED AT           LABELS            OPERATION STATUS
vrytwbhso558oil53m                prod          2021-04-20 21:20:53   release=052021-1  Deployed
```

## Notes

- Corrected from the official docs: `"https://apigee.googleapis.com/v1/organizations/$PROJECT_ID/environments/ENVIRONMENT_NAME"` in the request that checks that the environment group was created. That URL gets an environment; the environment group is read with `GET v1/organizations/{organizationsId}/envgroups/{envgroupsId}` (Apigee v1 Discovery document, `organizations.envgroups.get`).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Corrected from the official docs: `--labels=release=052021.1` (and `release=052021.1` in the `archives list` output). The gcloud 593.0.0 parser rejects that value ("argument --labels: Bad value [052021.1]: Only hyphens (-), underscores (_), lowercase characters, and numbers are allowed."), so the command and the output use `release=052021-1`.
- Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support." (the source labels it "Preview --- Archive deployment").
- `gcloud beta apigee archives deploy`, `gcloud beta apigee operations describe` and `gcloud beta apigee archives list` are beta commands; `--environment` and `--labels` exist in the gcloud 593.0.0 beta help.
- Source inconsistency: the source's first example response says `Using Apigee organization dev`, the later ones say `'prod'`, and the `state: IN_PROGRESS` example shows `done: true`; they are kept as the source writes them.
- Deploying to a production environment affects live traffic: try the steps in a disposable project first.
- The source also shows the UI click-paths for creating the local `prod` environment and `deployments.json` wizard.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/tutorial-promote (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [tutorial-deploy-apigee.md](./tutorial-deploy-apigee.md)
- [overview.md](./overview.md)
- [deploy-environment.md](./deploy-environment.md)
