---
source: https://docs.cloud.google.com/document-ai/docs/security
---

# Document AI Security, Compliance and Data Usage FAQ

Questions and answers on how Document AI protects data, which security and compliance features it supports, and how customer data is used, stored and accessed.

## Signature / Usage

The FAQ distinguishes batch requests, where the document is stored for a short time to perform the analysis, from online (synchronous) requests, where the document data is processed in memory and not persisted to disk. The page has no code; the online request below is the synchronous mode the FAQ describes. Snippet taken from https://docs.cloud.google.com/document-ai/docs/send-request (request body in `request.json`; see the send request page of this skill).

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID:process"
```

## Options / Props

### Security features against horizontal attacks

Document AI supports the following:

- Data residency (https://cloud.google.com/terms/data-residency)
- Deny policy (https://docs.cloud.google.com/iam/docs/deny-overview)
- VPC Service Controls (VPC-SC) (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products)
  - Identity groups and third-party identities in ingress and egress rules (https://docs.cloud.google.com/vpc-service-controls/docs/configure-identity-groups).
- Access Transparency (https://docs.cloud.google.com/assured-workloads/access-transparency/docs/supported-services)
- Customer-managed encryption keys (CMEK) (https://docs.cloud.google.com/kms/docs/using-other-products)
  - Using CMEK with Document AI (https://docs.cloud.google.com/document-ai/docs/cmek)

### Data storage

- Batch requests: the document is stored (encrypted with an ephemeral key, meaning that no human has access to it) for a short period of time in order to perform the analysis and return the results. For batch operations, the stored document is typically deleted immediately after the processing, with a failsafe Time to live (TTL) of one day. If the batch abends abnormally, the data may persist with a TTL of up to one day.
- Synchronous processes: for online (immediate response) operations, the document data (sent in the request) is processed in memory, encrypted in flight, and not persisted to disk. Google also temporarily logs some metadata about your Document AI API requests (such as the time the request was received and the size of the request) to improve the service and combat abuse. See Encryption in transit (https://docs.cloud.google.com/docs/security/encryption-in-transit) and Regions (https://docs.cloud.google.com/document-ai/docs/regions).

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/security (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Security of data sent to Document AI: the source refers to the Google Cloud Security page (https://docs.cloud.google.com/security/solutions).
- Compliance: Google Cloud undergoes regular independent third-party audits for standards such as ISO 27001, ISO 27017, ISO 27018, SOC 2, SOC 3, and PCI DSS (Compliance resource center: https://docs.cloud.google.com/security/compliance). Document AI is FedRAMP High compliant and HIPAA compliant.
- Google does not use any of your content (such as documents and predictions) for any purpose except to provide you with the Document AI service (section 17 of the Google Cloud Terms of Service), and never uses customer data to train Document AI models. Google won't make the documents you send available to the public or share them, except as necessary to provide the service (for example third-party vendors for storage or transmission of data, under appropriate security and confidentiality contractual obligations). Google does not claim any ownership of the content (including documents and predictions) you transmit; documents and custom models are considered (private) customer data. In the rare circumstance where both parties agree to such an arrangement, an explicit data sharing agreement is crafted.
- PII to redact before sharing documents with Google (sharing means sending documents to Google for support and professional services purposes, not documents processed through Document AI, which no Google employee ever sees): any information defined as personal identifiable data under applicable laws. Examples include date of birth, names of individuals, personal address, email address and telephone number of individuals, driver's license number, national ID number, employer identification number, bank account information (account IDs, routing numbers, SWIFT IDs), payment card number, gender, ethnicity, usernames and ID number of third parties, passport number, marital status, number of allowances or exemptions, dependent names, vehicle identifiers (VIN, license plates, etc.), and any other unique identifying number, characteristic, or code of an individual.
- You are not permitted to resell the Document AI service; you can still integrate Document AI into applications of independent value.
- All Document AI parsers support Access Transparency and access approvals. By default, Google support wouldn't have access to any customer data or applications. When access is required, customers can use the Access Approval process (it starts with a ticket in the Google support portal; the customer then receives a notification, usually email, and an option to authorize or deny access). Access Transparency gives customer visibility into all the tasks that Google support performs while they have access.
- Cloud KMS / CMEK key management and VPC Service Controls are covered by the `gcp-security` skill, and Access Transparency / Access Approval by `gcp-security-compliance`; this page only lists what Document AI supports.

## Related

- [create-dataset.md](./create-dataset.md)
- [label-documents.md](./label-documents.md)
