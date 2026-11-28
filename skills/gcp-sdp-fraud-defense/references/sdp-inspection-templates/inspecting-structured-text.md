---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-structured-text
---

# Inspecting Structured Text

Sensitive Data Protection can detect and classify sensitive data within structured content such as CSV. By inspecting or de-identifying as a table, the structure and columns provide additional clues that may enable better results for some use cases.

## Signature / Usage

### Inspect a table (Node.js)

The code requires that you first set up a Sensitive Data Protection client (Application Default Credentials). Tables support a variety of value types.

```javascript
// Imports the Google Cloud Data Loss Prevention library
const DLP = require('@google-cloud/dlp');

// Instantiates a client
const dlp = new DLP.DlpServiceClient();

// The project ID to run the API call under
// const projectId = 'my-project';

// The infoTypes of information to match
const infoTypes = [{name: 'PHONE_NUMBER'}];

// Table data
const tableData = {
  headers: [{name: 'name'}, {name: 'phone'}],
  rows: [
    {
      values: [{stringValue: 'John Doe'}, {stringValue: '(206) 555-0123'}],
    },
  ],
};

async function inspectTable() {
  // Specify the table to be inspected.
  const item = {
    table: tableData,
  };

  // Construct the configuration for the Inspect request.
  const inspectConfig = {
    infoTypes: infoTypes,
    includeQuote: true,
  };

  // Construct the Inspect request to be sent by the client.
  const request = {
    parent: `projects/${projectId}/locations/global`,
    inspectConfig: inspectConfig,
    item: item,
  };

  // Use the client to send the API request.
  const [response] = await dlp.inspectContent(request);

  // Print findings.
  const findings = response.result.findings;
  if (findings.length > 0) {
    console.log(`Findings: ${findings.length}\n`);
    findings.forEach(finding => {
      console.log(`InfoType: ${finding.infoType.name}`);
      console.log(`\tQuote: ${finding.quote}`);
      console.log(`\tLikelihood: ${finding.likelihood} \n`);
    });
  } else {
    console.log('No findings.');
  }
}
inspectTable();
```

### Inspect a table (REST)

```text
POST https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/content:inspect?key={YOUR_API_KEY}
```

Adapted (not in the official docs): removed the trailing comma after the `rows` array, which made the JSON invalid.

```json
{
  "item":{
    "table":{
      "headers": [{"name":"name"}, {"name":"phone"}],
      "rows": [{
        "values":[
          {"string_value": "John Doe"},
          {"string_value": "(206) 555-0123"}
        ]}
      ]
    }
  },
  "inspectConfig":{
    "infoTypes":[
      {
        "name":"PHONE_NUMBER"
      }
    ],
    "includeQuote":true
  }
}
```

## Notes

- Text versus structured text: the same request inspected as a plain string ("John Doe, (206) 555-0123") would provide less accurate findings because there are fewer contextual clues about the purpose of the number. When possible, parse your strings into a table object for the most accurate scan results.
- Corrected from the official docs: the REST input closes the `rows` array with `],` immediately before the closing `}` of `table`; the trailing comma makes the JSON invalid and was removed.
- In the source's JSON output, the finding `(206) 555-0123` carries `contentLocations[].recordLocation.fieldId.name` = `phone`, the column that contains it.
- The REST sample authenticates with `?key={YOUR_API_KEY}` as the source writes it; restrict any API key you use to the DLP API.
- The source also shows C#, Go, Java, PHP and Python table-inspection samples and the full JSON output; they are not repeated here.
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-structured-text (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [inspecting-text.md](./inspecting-text.md)
- [supported-file-types.md](./supported-file-types.md)
- [inspect-sensitive-text-api.md](./inspect-sensitive-text-api.md)
