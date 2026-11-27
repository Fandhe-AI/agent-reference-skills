---
source: https://docs.cloud.google.com/dataflow/docs/guides/templates/create-template-udf
---

# Extend Google-provided templates with user-defined functions (UDFs)

Some Google-provided Dataflow templates support user-defined functions (UDFs) that extend a template without modifying its code. You write a JavaScript or Python function (depending on the template), store the file in Cloud Storage and pass its location and the function name as template parameters. For each input element the template calls your function. The input is a single data element serialized as a JSON string and the function returns a serialized JSON string; the data format depends on the template.

## Signature / Usage

### No-op JavaScript UDF

```javascript
/*
 * @param {string} inJson input JSON message (stringified)
 * @return {?string} outJson output JSON message (stringified)
 */
function process(inJson) {
  const obj = JSON.parse(inJson);

  // Example data transformations:
  // Add a field: obj.newField = 1;
  // Modify a field: obj.existingField = '';
  // Filter a record: return null;

  return JSON.stringify(obj);
}
```

### Test a JavaScript UDF on the Nashorn engine (Cloud Shell, JDK 11)

```bash
jjs --language=es6
```

```text
> load('my_udf.js')
> var input = {"name":"user1"}
> var output = process(JSON.stringify(input))
> print(output)
```

### No-op Python UDF

```python
import json
def process(value):
  # Load the JSON string into a dictionary.
  data = json.loads(value)

  # Transform the data in some way.
  data['new_field'] = 'new_value'

  # Serialize the data back to JSON.
  return json.dumps(data)
```

### Enrich events

```javascript
function process(inJson) {
  const data = JSON.parse(inJson);

  // Add new field to track data source
  data.source = "source1";
  return JSON.stringify(data);
}
```

### Transform events

Reverts a Cloud Logging `LogEntry` to the original log string when available (`textPayload`).

Adapted (not in the official docs): the last line returned `JSON.stringify(obj)`, but only `data` is defined in the function; changed to `data`.

```javascript
function process(inJson) {
  const data = JSON.parse(inJson);

  if (data.textPayload) {
    return data.textPayload; // Return string value, and skip JSON.stringify
  }
  return JSON.stringify(data);
}
```

### Redact or remove event data

```javascript
function process(inJson) {
  const data = JSON.parse(inJson);

  // Normalize existing field values
  data.source = (data.source && data.source.toLowerCase()) || "unknown";

  // Redact existing field values
  if (data.sensitiveField) {
    data.sensitiveField = "REDACTED";
  }

  // Remove existing fields
  if (data.redundantField) {
    delete(data.redundantField);
  }

  return JSON.stringify(data);
}
```

### Route events (Splunk index)

Based on the Pub/Sub to Splunk template; `splunkIndexLookup` is a user-defined local function that maps events to indexes.

```javascript
function process(inJson) {
  const obj = JSON.parse(inJson);

  // Set index programmatically for data segregation in Splunk
  obj._metadata = {
    index: splunkIndexLookup(obj)
  }
  return JSON.stringify(obj);
}
```

### Route unrecognized events to the dead-letter queue

Adapted (not in the official docs): added the missing closing `}` of the function.

```javascript
function process(inJson) {
  const data = JSON.parse(inJson);

  // Route unrecognized events to the deadletter topic
  if (!data.hasOwnProperty('severity')) {
    throw new Error("Unrecognized event. eventId='" + data.Id + "'");
  }

  return JSON.stringify(data);
}
```

### Filter events

```javascript
function process(inJson) {
  const data = JSON.parse(inJson);

  // Drop events with certain field values
  if (data.severity == "DEBUG") {
    return null;
  }

  return JSON.stringify(data);
}
```

## Notes

- The relevant template parameter names (Cloud Storage location of the UDF file, function name) depend on the template; see each template's page. With some Google-provided templates you can create the UDF in the Google Cloud console (**Create job from template** > **Optional parameters** > **Create UDF**); the button is not available for all templates, so otherwise create the file locally and upload it to Cloud Storage.
- JavaScript UDFs run on the Nashorn JavaScript engine, which does not exactly match Node.js; for example `console.log()` and `Number.isNaN()` are not defined. Test on Nashorn before deploying.
- Python UDFs support dependency packages that are standard to Python and Apache Beam; they can't use third-party packages.
- Error handling: runtime UDF errors (syntax errors or uncaught exceptions) are typically written to a dead-letter location, with details depending on the template (the Pub/Sub Subscription to BigQuery template writes to an `_error_records` table). Throwing an exception for an element that shouldn't be processed sends it to the dead-letter location if the template supports one (for example Pub/Sub to JDBC). Returning `null` drops the element.
- Corrected from the official docs: the transform example ended with `return JSON.stringify(obj);` although the variable is `data`; the dead-letter routing example was missing the closing `}` of the function.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/templates/create-template-udf (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [provided-templates.md](./provided-templates.md)
- [dataflow-templates.md](./dataflow-templates.md)
