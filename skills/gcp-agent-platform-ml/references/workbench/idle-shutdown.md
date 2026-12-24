---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown
---

# Workbench idle shutdown

To help manage costs, Workbench instances shut down after being idle for a specific time period by default. Idle shutdown is enabled and set to shut down the instance after 180 inactive minutes by default; you can change the time or turn the feature off when you create an instance or on an existing instance.

## Signature / Usage

### gcloud

Idle shutdown is managed using the `metadata` flag. To enable it, create an instance with the `idle-timeout-seconds` key set to the number of seconds:

Adapted (not in the official docs): `--location=LOCATION` added, because the source command gives no location for the instance (see Notes).

```bash
gcloud workbench instances create INSTANCE_NAME --location=LOCATION --metadata=idle-timeout-seconds=86400
```

To change the period, update the value of the `idle-timeout-seconds` key:

Adapted (not in the official docs): `--location=LOCATION` added, because the source command gives no location for the instance (see Notes).

```bash
gcloud workbench instances update INSTANCE_NAME --location=LOCATION --metadata=idle-timeout-seconds=43200
```

To turn off idle shutdown:

Adapted (not in the official docs): `--location=LOCATION` added, because the source command gives no location for the instance (see Notes).

```bash
gcloud workbench instances update INSTANCE_NAME --location=LOCATION --metadata=idle-timeout-seconds=
```

### Terraform

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"
  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
      idle-timeout-seconds = "10800"
    }
  }
}
```

In the console, the source changes an existing instance on its **Software and security** tab (**Enable Idle Shutdown**, **Time of inactivity before shutdown (Minutes)**), where the value can be any integer from 10 to 1440.

## Notes

- Adapted from the official docs: the source commands omit the location, for example `gcloud workbench instances create INSTANCE_NAME --metadata=idle-timeout-seconds=86400`. The gcloud 593.0.0 help for `create` and `update` says the location attribute (the zone of the instance) is set by a fully specified instance name, the `--location` flag, or the `notebooks/location` property; `--location=LOCATION` is added here so the commands do not depend on the property. The gcloud 593.0.0 parser accepts both forms (it does not check the property).
- Requirement: guest attributes must be enabled. They are enabled by default; if turned off, set the `enable-guest-attributes` metadata key to `true`.
- Billing: while the instance is shut down there are no CPU or GPU usage charges except for scheduled executions that run during the shutdown; disk storage charges still apply. Turning idle shutdown off removes the shutdown for inactivity, so these charges continue until the instance is stopped.
- How it works: the instance shuts down when there is no kernel activity for the specified period. Running a cell or new output printing to a notebook resets the timer; CPU usage doesn't. Leaving JupyterLab open without interacting still lets the instance shut down.
- By default idle shutdown looks for activity in kernels at `127.0.0.1:8080/api/sessions`, `127.0.0.1:8080/api/terminals` and `127.0.0.1:8080/api/kernels`. Warning from the source: "By default Jupyter runs on port 8080. If this port is changed, idle shutdown won't detect any kernel activity."
- A scheduled execution of a notebook file in a shut-down instance still runs on schedule.
- A change to the idle shutdown timeout takes effect on a running instance without a restart from `workbench-instances` M155 and `workbench-instances-2603` `20261101-2130-rc0`.
- From `workbench-instances-2603` `20261130-2130-rc0`, idle shutdown doesn't stop an instance while an Antigravity Hub agent task runs, for up to 24 hours.
- The `workbench-instances` family used in the example reached end of support on December 15, 2026; create new instances with `workbench-instances-2603` (see [image-versioning.md](./image-versioning.md)).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-instances (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-instances-2603 (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update (gcloud 593.0.0 help, location attribute)

## Related

- [create.md](./create.md)
- [shut-down.md](./shut-down.md)
