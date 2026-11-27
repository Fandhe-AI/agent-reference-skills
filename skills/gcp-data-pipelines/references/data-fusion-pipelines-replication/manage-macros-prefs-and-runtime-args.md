---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/manage-macros-prefs-and-runtime-args
---

# Manage macros, preferences, and runtime arguments

Macros, preferences, and runtime arguments let you parameterize pipelines and create reusable templates. You set hierarchical defaults (system, namespace, application) and override values when previewing or running a pipeline.

## Signature / Usage

### Key terms

- **Macros**: placeholders within plugin configurations, written as variables enclosed within `${ }` such as `${input_file_path}`, replaced with actual values at runtime; this enables dynamic configuration for parameters such as file paths and table names.
- **Preferences**: predefined configurations at the system, namespace, application (which contains pipelines) and program levels; they set default values that pipelines and programs at lower levels can inherit.
- **Runtime arguments**: key-value pairs that supply values for macros, and potentially override preferences, when you deploy or run a pipeline; they adjust configurations per pipeline run without modifying the pipeline or preferences.

### Set up a macro

1. In Studio, go to the plugin node and click Properties.
2. Click the **M** next to the field where you want a macro (the **M** is a toggle; click again to reset the default value).
3. Enter a key for the macro, for example `${format.type}` in the Format field of the File source.

Example path values: `gs://${bucket.name}/${folder}/${file.name}` splits bucket, folder and file; for a static bucket use `gs://<BUCKET_NAME>/${folder}/${file.name}`.

### Set macro values

Set values for macros before you preview data and before you run a pipeline, in argument setter plugins, runtime arguments, application preferences, namespace preferences or system preferences. When a pipeline with macros runs, Cloud Data Fusion first checks for an argument setter plugin and uses its values; if there isn't one, or for macros it doesn't assign, it uses the pipeline runtime arguments. Runtime arguments inherit macros from application preferences, application preferences from namespace preferences, and namespace preferences from system preferences.

### Set preferences

- System: **System admin > Configuration > System preferences > Edit system preferences**, then **Save & Close**. Applies to all namespaces, applications and pipelines.
- Namespace: **System admin > Configuration > Namespaces**, select a namespace, **Preferences tab > Edit**, add or override, **Save & Close**. Takes precedence over system preferences.
- Application: **Control center**, the **Set preferences** wrench icon, edit or add. Overrides system and namespace preferences; when you run the deployed pipeline they appear as runtime arguments you can optionally edit.

### Set runtime arguments

- Preview: click **List > Configure** to set each macro value.
- Deployed pipeline: click the drop-down menu next to **Run** to open the **Runtime arguments** dialog and set each macro value.

### Worked example

A BigQuery sink table name must change dynamically. Use the macro `${output_table}` in the **Table name** field, set an application preference with the key `output_table` (the macro `${output_table}`) and the default value `data_staging`, and provide the runtime argument `output_table=final_analytics_data` when running. At execution the macro is replaced with `final_analytics_data`.

A pipeline configuration expression whose macro is resolved from runtime arguments (example from the macros page; with runtime arguments `hostname` = `examplepetstore.com`, `port` = `9991` and `server-address` = `${hostname}:${port}`, it becomes `examplepetstore.com:9991` at runtime):

```text
server-address: ${server-address}
```

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/manage-macros-prefs-and-runtime-args (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the worked example writes the macro as `${output_table}.` (and later as `${output_table},`), with the sentence's period or comma inside the code; the macro is `${output_table}`. The application preference and the runtime argument `output_table=final_analytics_data` use the key `output_table`.
- Macro names must be unique, so a system preference applies to every pipeline that uses that macro.
- A preference set at the system level populates namespace preferences, application preferences, and runtime arguments automatically; each level can override inherited values.
- When a pipeline runs: preferences for the relevant level are applied, runtime arguments override the preference values, and macros are resolved from the runtime arguments (or preferences if no runtime argument is provided).
- The source text has no code block of its own.
- Snippet taken from https://docs.cloud.google.com/data-fusion/docs/concepts/macros

## Related

- [macros.md](./macros.md)
- [orchestrate-pipelines.md](./orchestrate-pipelines.md)
- [deploy-and-run-pipelines.md](./deploy-and-run-pipelines.md)
