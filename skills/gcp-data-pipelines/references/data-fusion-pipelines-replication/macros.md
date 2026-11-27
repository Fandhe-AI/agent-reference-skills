---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/macros
---

# Macros and macro functions

Macros are placeholders in Cloud Data Fusion plugin property configurations, written as variables enclosed in `${ }` such as `${input_file_path}`. They are replaced with actual values at runtime, enabling dynamic file paths and table names. You can add a macro to any property field that has an **M** next to it; click the **M** to add the macro.

## Signature / Usage

In addition to macros, you can use the predefined macro functions `logicalStartTime()` and `secure()`.

### `logicalStartTime()`

Returns the logical start time of a pipeline run as a string. With no parameters it returns the start time in milliseconds.

```text
${logicalStartTime([timeFormat[,offset [,timezone])}
```

Example, with a logical start time of `2020-01-01T00:00:00` (at runtime the value becomes `2019-12-31T03:30:00`, because the offset `1d-4h+30m` translates to 20.5 hours before the logical start time):

```text
${logicalStartTime(yyyy-MM-dd'T'HH-mm-ss,1d-4h+30m)}
```

In the **Path** field of an Amazon S3 sink, to include the start time in milliseconds in a filename (for example `sales_012345671011.csv`):

```text
s3a://sales-data/sales_${logicalStartTime()}.csv
```

To include today's date (for example `sales_20210204.csv`):

```text
s3a://sales-data/sales_${logicalStartTime(yyyyMMdd)}.csv
```

To add a timestamp field to structured records, get the **Field Adder Transform** plugin from the Hub (it appears in the **Transform** list as **Add Field**), then enter the new field name and the `logicalStartTime()` macro function as the field value.

### `secure()`

Takes a single key and looks up its string value from the Secure Store. The key must already exist in the Secure Store. Example for the password property of a MySQL plugin:

```text
${secure(password)}
```

### Recursive macros

Macros can refer to other macros up to ten levels, evaluated from the innermost to the outermost argument. With runtime arguments `hostname` = `examplepetstore.com`, `port` = `9991` and `server-address` = `${hostname}:${port}`, this expression:

```text
server-address: ${server-address}
```

is replaced at runtime with `examplepetstore.com:9991`.

## Options / Props

### `logicalStartTime()` parameters (all optional)

| Parameter | Description |
|-----------|-------------|
| `timeFormat` | The time format pattern, in the format of a Java `SimpleDateFormat` |
| `offset` | Time offset before the logical start time |
| `timezone` | Timezone to be used for the logical start time |

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/macros (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- `logicalStartTime` is case sensitive: `${logicalstarttime()}` makes the pipeline fail.
- `secure()` is useful for performing a substitution with sensitive data; the macro pulls the value (for example the password) from the Secure Store at runtime.
- The source's S3 sink examples use the `s3a://` scheme.

## Related

- [manage-macros-prefs-and-runtime-args.md](./manage-macros-prefs-and-runtime-args.md)
- [studio-overview.md](./studio-overview.md)
