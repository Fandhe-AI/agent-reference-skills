---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/manage-compute-profiles
---

# Manage compute profiles

A compute profile specifies how and where a pipeline runs. It names a provisioner and holds the provisioner's configuration settings, which are used to create and delete the execution environment (for example a Managed Service for Apache Spark cluster, formerly Dataproc). Compute profiles can be assigned to batch pipelines.

## Signature / Usage

### Create profiles

Each compute profile has a scope, `system` or `user`:

- System compute profile: go to the **System admin** page in Studio, which lists all system compute profiles; usable by any namespace under it.
- User compute profile: go to **Namespace administration**, select the namespace; the profile exists only within that namespace and only pipelines in that namespace can use it.

### Profile resolution for a run

You can assign profiles as an instance default, a namespace default, a profile for manual runs of a batch pipeline, and a profile for a pipeline schedule. If a profile is set in the schedule that triggers a run (time schedules and schedules that other pipelines trigger), or if you run a pipeline manually and a profile is assigned to it, Cloud Data Fusion uses that profile. If no profile is set, it uses the default profile for the namespace; if there is none, the system default profile; if no system default is set, the built-in profile.

### Assign a default profile

In Studio click **System admin > Configuration > System compute profiles** and click the star next to the profile name. Alternatively set preferences through the Preferences Microservices:

- Instance default: key `system.profile.name`, value `system:<profile-name>` on the instance.
- Namespace default: key `system.profile.name`, value `<scope>:<profile-name>` on the namespace.

### Assign a profile for manual runs

On the pipeline detail page click **Configure > Compute config**, select a profile and click **Save**. Alternatively set a preference on the `DataPipelineWorkflow` entity with key `system.profile.name` and value `<scope>:<profile-name>`.

### Override a profile at run time

If settings are not locked, go to the Pipeline Details page, click **Configure**, choose a profile, click **Customize**, change settings and **Save**. You can also use runtime arguments or schedule properties:

- Override the profile: runtime argument key `system.profile.name`, value `<scope>:<profile-name>`.
- Override a profile property: key `system.profile.properties.<property-name>`. For example, to set `numWorkers` to `10`, use key `system.profile.properties.numWorkers` and value `10`.

A runtime argument that changes the execution environment for a run (example from the configure-clusters page; it sets executor memory to 4096 MB):

```text
"task.executor.system.resources.memory": 4096
```

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/manage-compute-profiles (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- By default Cloud Data Fusion uses Autoscale as the compute profile (Managed Service for Apache Spark Autoscaling). The **Total cores** column on the **Compute config** page shows the maximum vCPUs the profile can scale to, such as `Up to 84`.
- Autoscaling can increase costs. It is not recommended for real-time pipelines or replication jobs because clusters only scale up and there might be increased costs from additional clusters.
- When a profile is created, each configuration setting can be made immutable by locking it; unlocked settings can be overridden at runtime.
- The source's example setup: an administrator creates small (5-node), medium (20-node) and large (50-node) profiles with the Google Cloud credentials needed to create and delete clusters.
- The source has no code block of its own. The borrowed runtime argument is the configure-clusters page's fix for executor memory pressure; this page's own runtime arguments (`system.profile.name`, `system.profile.properties.<property-name>`) are written inline in the source and have no block.
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/concepts/configure-clusters

## Related

- [configure-clusters.md](./configure-clusters.md)
- [deploy-and-run-pipelines.md](./deploy-and-run-pipelines.md)
- [manage-macros-prefs-and-runtime-args.md](./manage-macros-prefs-and-runtime-args.md)
