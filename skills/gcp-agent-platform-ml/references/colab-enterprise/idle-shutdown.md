---
source: https://docs.cloud.google.com/colab/docs/idle-shutdown
---

# Idle shutdown

Colab Enterprise runtimes shut down after 180 minutes of inactivity by default. Change the period, or turn the feature off, when you create a runtime template.

## Signature / Usage

### Create a runtime template with idle shutdown settings (gcloud, Linux, macOS, or Cloud Shell)

Replace `DISPLAY_NAME`, `INACTIVITY_DURATION`, `PROJECT_ID`, and `REGION`.

```bash
gcloud colab runtime-templates create --display-name=DISPLAY_NAME \
    --idle-shutdown-timeout=INACTIVITY_DURATION \
    --project=PROJECT_ID \
    --region=REGION
```

## Notes

- Default: enabled, 180 minutes of inactivity. `INACTIVITY_DURATION`: the duration of inactivity before the runtime shuts down; an input of `0s` turns off the idle shutdown feature, and the valid range of values is from 10 minutes (`10m`) to 24 hours (`24h`). In the Console (**Configure compute > Idle shutdown**), **Time of inactivity before shutdown (Minutes)** can be any integer from 10 to 1440; clear **Enable idle shutdown** to turn it off.
- gcloud flag `--idle-shutdown-timeout` (default `3h`, `0s` disables, range [10m, 24h]) was checked against gcloud 593.0.0 help (`gcloud colab runtime-templates create`). The gcloud 593.0.0 parser rejects the literal placeholder `INACTIVITY_DURATION` (it expects a duration such as `10m`).
- Required role: Colab Enterprise Admin (`roles/aiplatform.colabEnterpriseAdmin`) IAM role on the project.
- How it works: the runtime shuts down when there's no kernel activity for the specified time period and the runtime isn't connected to a notebook. To disconnect a runtime from a notebook, close the notebook; leaving a notebook open while connected to a runtime prevents the runtime from shutting down.
- After you create a runtime template its configuration can't be changed (as stated on this page), so you can't change the idle shutdown settings of a runtime or template; create a new template with the settings you want and use a runtime generated from it. The runtimes page describes editing a template's Python version; see the source inconsistency note in runtimes.md.
- Turning idle shutdown off (`0s`): the runtimes page says compute charges aren't generated only while runtimes are shut down (boot disk and data disk storage is still charged), so a runtime without idle shutdown keeps generating compute charges until it is stopped.
- Console Environment default: this page says "Latest (currently Python 3.13)".
- The source also shows the Console steps, and the Windows PowerShell and cmd.exe variants of the command.
- Former name: Vertex AI Colab Enterprise.
- Source: https://docs.cloud.google.com/colab/docs/idle-shutdown (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/colab/docs/runtimes (runtime charges, retrieved 2026-11-28)

## Related

- [create-runtime-template.md](./create-runtime-template.md)
- [runtimes.md](./runtimes.md)
- [create-runtime.md](./create-runtime.md)
