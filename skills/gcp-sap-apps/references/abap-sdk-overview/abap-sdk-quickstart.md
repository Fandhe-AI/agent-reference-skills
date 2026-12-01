---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart
---

# ABAP SDK quickstarts index

A curated list of quickstarts for trying the ABAP SDK for Google Cloud: the SAP BTP edition (v1.1) and the on-premises or any cloud edition (v1.15). Each quickstart gives a basic understanding of the fundamentals used at scale in a development environment. The quickstart pages themselves are in the category `abap-sdk-quickstarts` of this skill.

## Signature / Usage

Quickstart repositories on GitHub:

- SAP BTP edition: https://github.com/GoogleCloudPlatform/abapsdk-btp-samples/tree/main/src/zgoog_sdk_btp_quickstart
- On-premises or any cloud edition: https://github.com/GoogleCloudPlatform/google-cloud-abap/tree/main/abap-sdk/ZGOOG_SDK_QUICKSTART

The Cloud Run functions quickstart invokes this 2nd gen HTTP function (the block is the one the quickstart shows):

```javascript
  exports.helloWorld = (req, res) => {
  let name = req.body.name || req.query.name;
  let full_name = `${req.body.firstname} ${req.body.lastname}`;
  res.status(200).send(`Hello ${name}! Full Name: ${full_name}`);
};
```

## Options / Props

| Quickstart | Section on the source page | SAP BTP edition v1.1 | On-premises or any cloud edition v1.15 |
| --- | --- | --- | --- |
| Validate addresses: parse, standardize and validate business addresses stored in SAP | Maps platform | yes | yes |
| Publish messages to Google Cloud Pub/Sub: publish messages to a Pub/Sub topic | Messaging and data analytics | yes | yes |
| Process documents: extract structured data from documents using the pre-trained invoice processor model and analyze the data | Vertex AI | yes | yes |
| Translate text: translate text in real time using Google's neural machine translation and custom machine learning models | Vertex AI | yes | yes |
| Call Vertex AI Agents: call Vertex AI Agents from the ABAP environment | Vertex AI Agents | no | yes |
| Invoke Cloud Run functions: invoke a function that publishes a message constructed from the arguments that the function receives | Cloud Run functions | no | yes |

## Notes

- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/quickstart (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-cloud-functions ; the block is copied with the common leading indentation removed, so the first four lines keep two spaces as in the source (its last line is indented less).
- The quickstart "Call Vertex AI Agents" (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-call-vertex-ai-agent) is covered by the category `abap-sdk-vertex-ai-setup` in this skill.
- Cloud Run functions itself is covered by the gcp-run skill, Pub/Sub by gcp-messaging-workflows, Document AI and Cloud Translation by gcp-ai-apis.

## Related

- [abap-sdk-overview.md](./abap-sdk-overview.md)
- [abap-sdk-getting-support-diag-info.md](./abap-sdk-getting-support-diag-info.md)
