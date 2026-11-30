---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/decommission-org
---

# Decommission an organization from Apigee hybrid

This page applies to Apigee hybrid v1.17. Decommissioning an org means deleting all data related to the org across all Cassandra pods in all Kubernetes clusters. Warning from the source: "Please ensure there is no live traffic going to the org you plan to remove." Only one org can be decommissioned at a time.

## Signature / Usage

### 1. Back up the org

Trigger a hybrid backup job (enable backups first if they are not enabled; in multi-region setups use the hybrid deployment in the primary region):

```bash
kubectl create job -n APIGEE_NAMESPACE --from=cronjob/apigee-cassandra-backup BACKUP_JOB_NAME
```

### 2. (Optional) Move telemetry to another org or project

Run this for the org that receives the data, with that org's overrides file. Run it from your `APIGEE_HELM_CHARTS_HOME` directory, because the chart path `apigee-telemetry/` is relative:

```bash
helm upgrade telemetry apigee-telemetry/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

Adapted (not in the official docs): the backticks around `gcpProjectID:` would run it as a shell command substitution; they are removed.

```bash
kubectl -n APIGEE_NAMESPACE get apigeetelemetry apigee-telemetry -oyaml | grep gcpProjectID:
```

### 3. Delete the org's Kubernetes resources

Set the Kubernetes context to the source cluster:

```bash
kubectl config current-context
```

```bash
kubectl config get-contexts
```

```bash
kubectl config use-context CONTEXT_NAME
```

Delete the virtualhost (repeat for each environment group), the environments (repeat for each environment) and the Apigee org:

Adapted (not in the official docs): the Helm release name placeholder `ENV_GROUP_RELEASE_NAME` replaces `ENV_GROUP_NAME`; the release name can differ from the environment group name.

```bash
helm -n APIGEE_NAMESPACE delete ENV_GROUP_RELEASE_NAME
```

Adapted (not in the official docs): the Helm release name placeholder `ENV_RELEASE_NAME` replaces `ENV_NAME`; the release name can differ from the environment name.

```bash
helm -n APIGEE_NAMESPACE delete ENV_RELEASE_NAME
```

Adapted (not in the official docs): the Helm release name placeholder `ORG_RELEASE_NAME` replaces `ORG_NAME`, which this page also uses for the underscore form of the org name in the Cassandra commands.

```bash
helm -n APIGEE_NAMESPACE delete ORG_RELEASE_NAME
```

### 4. Delete the org data (irreversible)

List the org's Cassandra data directories from the `apigee-cassandra-default-0` pod; copy the names shown in the output:

```bash
kubectl exec -it -n APIGEE_NAMESPACE apigee-cassandra-default-0 -- /bin/bash
```

```bash
find /opt/apigee/data/apigee-cassandra/ -iname '*ORG_NAME_hybrid' -type d -maxdepth 2 -printf "%f\n"
```

In a Cassandra debug client pod (`cqlsh` prompt), check the keyspaces and drop each keyspace from the list:

```text
desc keyspaces;
```

```text
drop keyspace KEYSPACE_NAME;
```

Rolling restart of all Cassandra pods, one pod at a time:

```bash
kubectl get apigeeds -n APIGEE_NAMESPACE
```

```bash
kubectl delete pod -n APIGEE_NAMESPACE CASSANDRA_POD_NAME
```

```bash
kubectl get pods -n APIGEE_NAMESPACE
```

On every Cassandra pod in every hybrid region, remove the leftover data directories:

```bash
kubectl exec -it -n APIGEE_NAMESPACE CASSANDRA_POD_NAME -- /bin/bash
```

```bash
find /opt/apigee/data/apigee-cassandra/ -iname '*ORG_NAME_hybrid' -type d -maxdepth 2
```

```bash
find /opt/apigee/data/apigee-cassandra/ -iname '*ORG_NAME_hybrid' -type d -maxdepth 2 -exec rm -rf {} +
```

## Options / Props

### Helm release names

| Placeholder | Description |
|-------------|-------------|
| `ENV_GROUP_RELEASE_NAME` | Name with which you installed the `apigee-virtualhost` chart for the environment group, usually the environment group name; see `helm -n APIGEE_NAMESPACE list`. |
| `ENV_RELEASE_NAME` | Name with which you installed the `apigee-env` chart for the environment, usually the environment name. |
| `ORG_RELEASE_NAME` | Name with which you installed the `apigee-org` chart, usually your organization name as written in `overrides.yaml` (with dashes, not the underscore form below). |

### How to get `ORG_NAME` for the Cassandra commands

| Step | Instruction |
|------|-------------|
| 1 | Retrieve the org name from the org's `overrides.yaml` file. |
| 2 | If the org name contains any dashes ("-"), replace them with underscores ("_"). |

### Limitations

| Limitation | Description |
|------------|-------------|
| One org at a time | Decommissioning multiple orgs simultaneously is not supported. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/decommission-org (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `helm delete` commands used `ENV_GROUP_NAME`, `ENV_NAME` and `ORG_NAME`; Helm needs the release names, which the other v1.17 operations pages write as `ENV_GROUP_RELEASE_NAME` and `ENV_RELEASE_NAME` and which must be unique (for example `prod-envgroup` when an environment is also named `prod`; https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade).
- Corrected from the official docs: the telemetry check read ``grep `gcpProjectID:` `` (with backticks).
- Irreversible: the source states "Once this step is complete all org data will be gone from the hybrid deployment." The `drop keyspace` commands and `rm -rf` remove the org data from Cassandra; the `rm -rf` command removes directories on the Cassandra pods in all hybrid regions. Try the procedure in a disposable project first and verify the backup first.
- The backup job: `BACKUP_JOB_NAME` can be any valid container name. After the job completes, use "Check the status of the backup job" and "Check the backup logs" in Monitoring backups (v1.17 docs) to verify the backup. See Cassandra backup overview for hybrid backups.
- For step 2, if you see `Error: UPGRADE FAILED: "*ORG_NAME*" has no deployed releases`, replace `upgrade` with `install` and try again. The source's example: if the org to be decommissioned is "test-dev", the `overrides.yaml` file should contain `org: test-dev`.
- Step 3 sets the context to the correct cluster; the source shows sample `kubectl config get-contexts` output. Use `kubectl config use-context CONTEXT_NAME` where `CONTEXT_NAME` is the context for the cluster and region.
- Step 4: create the Cassandra debug client pod as described in "Create a client container for debugging" in the Cassandra troubleshooting playbook (https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/cassandra/ts-cassandra#create-a-client-container-for-debugging) and continue after you get a `cqlsh` prompt. `desc keyspaces;` must return no errors. The rolling restart can be in any order as long as one Cassandra pod is restarted at a time; the state of `kubectl get apigeeds` must show `Running`, and wait for each restarted pod to reach `Running` before the next one. For multi-region deployments, restart the Cassandra pods in each hybrid region.

## Related

- [decommission-region.md](./decommission-region.md)
- [uninstall.md](./uninstall.md)
