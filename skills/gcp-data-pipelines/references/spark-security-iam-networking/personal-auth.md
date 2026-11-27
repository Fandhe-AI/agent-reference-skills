---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam/personal-auth
---

# Personal Cluster Authentication

Personal Cluster Authentication lets interactive workloads on a cluster run as your user identity, so calls to other Google Cloud resources such as Cloud Storage are authenticated as you instead of the cluster service account. It is only supported when calling Google Cloud services that support credential access boundaries.

## Signature / Usage

### Create a cluster and enable an interactive session

Find the email address of your active account:

```bash
gcloud auth list --filter=status=ACTIVE --format="value(account)"
```

Create a cluster:

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --properties=dataproc:dataproc.personal-auth.user=your-email-address \
    --enable-component-gateway \
    --optional-components=JUPYTER \
    --region=REGION
```

Enable a credential propagation session (keep it running; `Ctrl-C` ends the session):

```bash
gcloud dataproc clusters enable-personal-auth-session \
    --region=REGION \
    CLUSTER_NAME
```

```text
Injecting initial credentials into the cluster CLUSTER_NAME...done.
Periodically refreshing credentials for cluster CLUSTER_NAME. This will continue running until the command is interrupted...
```

Downscoped access boundary example restricting access to the cluster staging bucket:

```bash
 gcloud dataproc clusters enable-personal-auth-session \
    --project=PROJECT_ID \
    --region=REGION \
    --access-boundary=<(echo -n "{ \
 \"access_boundary\": { \
    \"accessBoundaryRules\": [{ \
       \"availableResource\": \"//storage.googleapis.com/projects/_/buckets/$(gcloud dataproc clusters describe --project=PROJECT_ID --region=REGION CLUSTER_NAME --format="value(config.configBucket)")\", \
       \"availablePermissions\": [ \
       \"inRole:roles/storage.objectViewer\", \
       \"inRole:roles/storage.objectCreator\", \
       \"inRole:roles/storage.objectAdmin\", \
       \"inRole:roles/storage.legacyBucketReader\" \
       ] \
    }] \
 } \
 }") \
    CLUSTER_NAME
```

### Access Jupyter and verify

```bash
gcloud dataproc clusters describe CLUSTER_NAME --region=REGION
```

```text
...
JupyterLab: https://UUID-dot-us-central1.dataproc.googleusercontent.com/jupyter/lab/
...
```

In a Jupyter terminal, authenticate with Kerberos (run `gcloud auth list` first and check that only your username is active, then `klist` to verify the TGT):

```bash
kinit -kt /etc/security/keytab/dataproc.service.keytab managed-spark/$(hostname -f)
```

Create a file, copy it to Cloud Storage, make it private and check:

```bash
echo "A rose by any other name would smell as sweet" > /tmp/rose.txt
```

```bash
gcloud storage cp /tmp/rose.txt gs://bucket-name/rose.txt
```

```bash
gcloud storage objects update gs://bucket-name/rose.txt --predefined-acl=private
```

```bash
gcloud storage objects describe gs://bucket-name/rose.txt
```

### Run a PySpark job from Jupyter

```python
text_file = sc.textFile("gs://bucket-name/rose.txt")
counts = text_file.flatMap(lambda line: line.split(" ")) \
         .map(lambda word: (word, 1)) \
         .reduceByKey(lambda a, b: a + b)
print(counts.collect())
```

### Cleanup

```bash
gcloud dataproc clusters delete CLUSTER_NAME --region=REGION
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/iam/personal-auth (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Formerly Dataproc on Compute Engine (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The gcloud group stays `dataproc`.
- Considerations: the cluster is usable only by your identity (other users can't run jobs or reach Component Gateway endpoints); SSH access and Compute Engine features such as startup scripts are blocked on all VMs; Kerberos is enabled automatically for intra-cluster communication, but all Kerberos identities interact with Google Cloud resources as the same user; custom images are not supported; workflows are not supported; it is intended only for interactive jobs by an individual (human) user, and long-running jobs should use an appropriate service account identity.
- The create command sets the cluster property `dataproc:dataproc.personal-auth.user` (through `--properties`) to the email address of your active account found with `gcloud auth list`, and uses `--enable-component-gateway` and `--optional-components=JUPYTER` so that Jupyter can be reached through Component Gateway.
- Propagated credentials are downscoped with a Credential Access Boundary; the default boundary is limited to reading and writing Cloud Storage objects in buckets owned by the same project that contains the cluster. Pass `--access-boundary` to `enable-personal-auth-session` to define a non-default access boundary (the downscoped example restricts access to the cluster staging bucket).
- Personal Cluster Authentication uses Compute Engine guest attributes; if the guest attributes feature is disabled, it fails.
- The `--access-boundary=<(...)` argument in the downscoped example is bash / zsh process substitution, not a placeholder; the gcloud 593.0.0 parse check (which does not run a shell) reports it as an unrecognized argument, while `bash -n` accepts the block.
- The source's Kerberos principal `managed-spark/$(hostname -f)` (keytab `/etc/security/keytab/dataproc.service.keytab`) is kept as written in both the gcloud and Console variants; the principal name is not confirmed in another official source.
- Source inconsistency: the gcloud variant of the page runs `gcloud storage objects describe gs://$BUCKET/rose.txt` with an unset `$BUCKET`, while the Console variant uses `gs://bucket-name/rose.txt`; the Console variant is shown here.
- Cleanup deletes the cluster: try this in a disposable project first.
- The source also shows Console steps for Jupyter, sample output screenshots and an audit-log check.

## Related

- [service-accounts.md](./service-accounts.md)
- [principals.md](./principals.md)
- [security-best-practices.md](./security-best-practices.md)
