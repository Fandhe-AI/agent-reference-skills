---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/workflow-parameters
---

# Parameterize workflow templates

If a workflow template runs multiple times with different values, define parameters in the template (parameterize it) and pass different values each time you run it. Parameters can be added when you create or update the template.

## Signature / Usage

### Parameterized managed-cluster template (YAML, after parameterization)

Sample teragen-terasort template with four parameters: CLUSTER, NUM_ROWS, GEN_OUT and SORT_OUT.

```yaml
placement:
  managedCluster:
    clusterName: 'to-be-determined'
    config:
      gceClusterConfig:
        zoneUri: us-central1-a
jobs:
- hadoopJob:
    args:
    - teragen
    - '10000'
    - hdfs:///gen/
    mainJarFileUri: file:///usr/lib/hadoop-mapreduce/hadoop-mapreduce-examples.jar
  stepId: teragen
- hadoopJob:
    args:
    - terasort
    - hdfs:///gen/
    - hdfs:///sort/
    mainJarFileUri: file:///usr/lib/hadoop-mapreduce/hadoop-mapreduce-examples.jar
  prerequisiteStepIds:
  - teragen
  stepId: terasort
parameters:
- description: The managed cluster name prefix
  fields:
  - placement.managedCluster.clusterName
  name: CLUSTER
- description: The number of rows to generate
  fields:
  - jobs['teragen'].hadoopJob.args[1]
  name: NUM_ROWS
  validation:
    values:
      values:
      - '1000'
      - '10000'
      - '100000'
- description: Output directory for teragen
  fields:
  - jobs['teragen'].hadoopJob.args[2]
  - jobs['terasort'].hadoopJob.args[1]
  name: GEN_OUT
  validation:
    regex:
      regexes:
      - hdfs:///.*
- description: Output directory for terasort
  fields:
  - jobs['terasort'].hadoopJob.args[2]
  name: SORT_OUT
  validation:
    regex:
      regexes:
      - hdfs:///.*
```

### Parameterized cluster-selector template

Three parameters: CLUSTER, NUM_ROWS and OUTPUT_DIR.

Adapted (not in the official docs): added `mainJarFileUri: file:///usr/lib/hadoop-mapreduce/hadoop-mapreduce-examples.jar`, the jar of the managed-cluster teragen job on this page, because a Hadoop job needs a main jar or a main class (see Notes).

```yaml
placement:
  clusterSelector:
    clusterLabels:
      goog-dataproc-cluster-name: 'to-be-determined'
jobs:
  - stepId: teragen
    hadoopJob:
      args:
      - 'teragen'
      - 'tbd number of rows'
      - 'tbd output directory'
      mainJarFileUri: file:///usr/lib/hadoop-mapreduce/hadoop-mapreduce-examples.jar
parameters:
- name: CLUSTER
  fields:
  - placement.clusterSelector.clusterLabels['goog-dataproc-cluster-name']
- name: NUM_ROWS
  fields:
  - jobs['teragen'].hadoopJob.args[1]
- name: OUTPUT_DIR
  fields:
  - jobs['teragen'].hadoopJob.args[2]
```

### Import the YAML file

Create or update the parameterized template (the source accepts either the template `id` or the fully qualified `name`, `projects/projectId/regions/region/workflowTemplates/template_id`):

```text
gcloud dataproc workflow-templates import template-ID or template-name \
    --region=region \
    --source=template.yaml
```

### Pass parameters when instantiating

```bash
gcloud dataproc workflow-templates instantiate my-template \
    --region=region \
    --parameters=CLUSTER=cluster,NUM_ROWS=1000,GEN_OUT=hdfs:///gen_20180601/,SORT_OUT=hdfs:///sort_20180601
```

Adapted (not in the official docs): added the template positional argument `TEMPLATE_ID` and `--region=REGION`, which the source omits in this cluster-selector example (the gcloud 593.0.0 help says the template "must be specified"; the source's other instantiate example passes `--region`).

```bash
gcloud dataproc workflow-templates instantiate TEMPLATE_ID \
  --region=REGION \
  --parameters CLUSTER=my-cluster,NUM_ROWS=10000,OUTPUT_DIR=hdfs://some/dir
```

### REST: instantiate with parameters

`POST https://dataproc.googleapis.com/v1/projects/my-project/regions/us-central1/workflowTemplates/my-template:instantiate`

```json
{
  "parameters": {
    "CLUSTER": "clusterA",
    "NUM_ROWS": "1000",
    "GEN_OUT": "hdfs:///gen_20180601/",
    "SORT_OUT": "hdfs:///sort_20180601/"
  }
}
```

## Notes

- Parameter attributes: `name` (required) is a unix-style variable name, used as the key when providing a value later; `fields` (required) is a list of field paths the parameter replaces, and a field can appear in at most one parameter's list of field paths; `description` (optional) is a brief description; `validation` (optional) is either a list of allowed values or a list of regular expressions a value must match.
- Parameterizable fields: labels, file URIs, the managed cluster name (the user-supplied name is used as a prefix with random characters appended; the cluster is deleted at the end of the workflow), job properties, job arguments, script variables (in HiveJob, SparkSqlJob and PigJob), main class (in HadoopJob and SparkJob), zone (in ClusterSelector), and the number of instances (`numInstances`) in a master or worker instance group.
- Field path syntax: managed cluster name `placement.managedCluster.clusterName`; map values by key, for example `labels['key']`, `placement.clusterSelector.clusterLabels['key']`, `placement.managedCluster.labels['key']`, `jobs['step-id'].labels['key']`; jobs by step-id, for example `jobs['step-id'].hadoopJob.mainJarFileUri`, `jobs['step-id'].hiveJob.queryFileUri`, `jobs['step-id'].pySparkJob.mainPythonFileUri`, `jobs['step-id'].hadoopJob.jarFileUris[0]`, `jobs['step-id'].hadoopJob.archiveUris[0]`, `jobs['step-id'].hadoopJob.fileUris[0]`, `jobs['step-id'].pySparkJob.pythonFileUris[0]`; repeated-field items by zero-based index, for example `jobs['step-id'].sparkJob.args[0]`; other examples `jobs['step-id'].hadoopJob.args[0]`, `jobs['step-id'].hadoopJob.properties['key']`, `jobs['step-id'].hiveJob.scriptVariables['key']`, `placement.clusterSelector.zone`. Invalid (whole map or repeated field): `placement.clusterSelector.clusterLabels`, `jobs['step-id'].sparkJob.args`.
- Parameterizing cluster selector labels lets you choose the cluster where the workflow runs each time.
- A value must be supplied for every parameter defined in the template; supplied values override values in the template.
- The gcloud CLI cannot run a workflow directly from a YAML file that defines a parameterized template: import the YAML first, then pass parameters when instantiating. If a template with the same name exists, import overwrites it and increments its version.
- You cannot pass parameters to a parameterized template with the `workflowTemplates.instantiateInline` API.
- A field path is similar in syntax to a protobuf `FieldMask`; maps and repeated fields cannot be parameterized in their entirety.
- Corrected from the official docs: the cluster-selector instantiate example is `gcloud dataproc workflow-templates instantiate \` followed by `--parameters CLUSTER=my-cluster,NUM_ROWS=10000,OUTPUT_DIR=hdfs://some/dir`, with no template ID or `--region`. `TEMPLATE_ID` and `REGION` are placeholders.
- The import template block is pseudo-code (`template-ID or template-name`). The source also shows the same template before parameterization and a `workflowTemplates.create` request body with the four parameters (omitted).
- Formerly called Dataproc; the gcloud group stays `dataproc`.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/workflow-parameters (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the cluster-selector template's `teragen` step has a `hadoopJob` with only `args`. A Hadoop job needs its driver: the gcloud 593.0.0 help for `gcloud dataproc jobs submit hadoop` requires "Exactly one of" `--class=MAIN_CLASS` or `--jar=MAIN_JAR`, and the `dataproc` v1 Discovery document's `HadoopJob` has `mainJarFileUri` ("The HCFS URI of the jar file containing the main class") and `mainClass`. The template adds the `mainJarFileUri` of the managed-cluster template's `teragen` step, `file:///usr/lib/hadoop-mapreduce/hadoop-mapreduce-examples.jar`.

## Related

- [overview.md](./overview.md)
- [use-workflows.md](./use-workflows.md)
