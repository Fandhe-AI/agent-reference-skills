---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/deploy-and-run-pipelines
---

# Deploy, run and schedule pipelines

Deploying turns a pipeline design into an executable workflow. After deployment you run pipelines on demand, on a schedule, or through incoming triggers. This page also covers run record retention and creating a schedule (for example, daily at 1:00 AM UTC).

## Signature / Usage

### Deploy

After you finish designing and debugging a pipeline and are satisfied with the data in Preview, deploy it. Studio creates the workflow and corresponding Apache Spark jobs in the background. A deployed pipeline name must be unique in the namespace; you might be prompted to enter a unique name.

### Run

- On demand: open a deployed pipeline and click **Run**.
- On a schedule: open a deployed pipeline and click **Schedule** (see below).
- Triggered when another pipeline completes: open a deployed pipeline and click **Incoming triggers**.

If the pipeline has macros, set the runtime arguments for each macro; you can also review and change the pipeline configurations before running. Status moves through **Provisioning**, **Starting**, **Running**, and **Succeeded**; you can stop the pipeline at any time. Studio saves a pipeline's history each time it runs, and you can toggle between runtime versions. If instrumentation is enabled, click **Properties** on a node (source, transformation or sink) to see its metrics, and **Summary** for run details.

### Schedule a deployed pipeline

1. Open the instance in Studio (**Instances** > **View instance**), go to the **List** page and, in the **Deployed** tab, choose a pipeline. The **Pipeline** page is where you create, edit, or suspend a schedule. If you don't have a deployed pipeline, create one with the quickstart.
2. Click **Schedule** and use the **Basic** or **Advanced** tab.
   - **Basic**: frequency (such as `Every 5 minutes` and `Repeats every 30 days`), start time in UTC, maximum concurrent runs (up to ten runs; if there are already ten pipelines running, the scheduled run that you're creating won't run), and the Compute Engine profile (the default is the Managed Service for Apache Spark compute profile).
   - **Advanced**: define the schedule in cron syntax and choose up to ten runs in **Maximum concurrent runs** (same limit).
3. Click **Save and start schedule** (or **Save schedule** to start it later).

Change, start, or suspend a schedule from the **Pipeline** page; to suspend, click **Unschedule**.

### Retain run records longer than 30 days (REST API)

Update the `app.run.records.ttl` options. Replace `PROJECT_NAME` with the Google Cloud project name, `REGION_NAME` with the instance's region (for example `us-east4`), `INSTANCE_NAME` with the instance ID, `DAYS` with the time, in days, to retain run records for old pipeline runs (for example `30`) and `HOURS` with the frequency, in hours, to check for and delete old run records (for example `24`).

Adapted (not in the official docs): the source opens the URL's single quote at the end of the first line (so the URL starts with a line break) and puts `-d` on its own line without `\`, which the shell runs as a separate command; here the URL is one quoted string and the lines are joined with `\` continuations.

```bash
curl -X PATCH -H 'Content-Type: application/json' -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://datafusion.googleapis.com/v1beta1/projects/PROJECT_NAME/locations/REGION_NAME/instances/INSTANCE_NAME?updateMask=options' \
  -d '{ "options": { "app.run.records.ttl.days": "DAYS", "app.run.records.ttl.frequency.hours": "HOURS" } }'
```

Example:

Adapted (not in the official docs): the same quoting and line-continuation fix as the previous block.

```bash
curl -X PATCH -H 'Content-Type: application/json' -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://datafusion.googleapis.com/v1beta1/projects/project-1/locations/us-east4/instances/data-fusion-instance-1?updateMask=options' \
  -d '{ "options": { "app.run.records.ttl.days": "30", "app.run.records.ttl.frequency.hours": "24" } }'
```

## Notes

- By default you can view the last 30 days of run records; Cloud Data Fusion deletes them after that period unless you extend it through the REST API. Extending run record retention doesn't extend pipeline log retention in Studio, which is seven days by default.
- Storing run records for longer periods could affect the performance of the web interface.
- When setting the cron syntax and entering values in the **Days of the week** field, consider `1` as `Sunday`. To schedule weekdays only and skip the weekend, enter `2,3,4,5,6`.
- Corrected from the official docs: the source writes `-H "Authorization: Bearer $(gcloud auth print-access-token)" '` at the end of the first line, `https://datafusion.googleapis.com/v1beta1/projects/PROJECT_NAME/locations/REGION_NAME/instances/INSTANCE_NAME?updateMask=options'` on the second and `-d '{ "options": ... }'` on the third, with no line continuations. The v1beta1 `instances.patch` method (`PATCH v1beta1/{+name}` with `updateMask`) and the `Instance` field `options` exist in the Discovery document.
- The PATCH changes a live instance; try it on a disposable instance first.
- The schedule page shows no code; its Console steps are merged here.
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/deploy-and-run-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/schedule-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [orchestrate-pipelines.md](./orchestrate-pipelines.md)
- [manage-macros-prefs-and-runtime-args.md](./manage-macros-prefs-and-runtime-args.md)
- [manage-compute-profiles.md](./manage-compute-profiles.md)
