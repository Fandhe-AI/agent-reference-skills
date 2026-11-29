---
source: https://docs.cloud.google.com/document-ai/docs/custom-splitter
---

# Custom Splitter

Custom splitter splits composite documents (documents made up of multiple classes, for example a mortgage package with an application, income verification and photo ID) into single-class logical documents by identifying each logical document. It can be used out of the box (pretrained, generative AI) or trained from the ground up with your own documents and classes. Typically you then route each identified document to an appropriate extraction processor.

## Signature / Usage

Sample paths used in the Console guide (Source path field):

### Import an unlabeled document (Document label: None, Dataset split: Unassigned)

```text
cloud-samples-data/documentai/Custom/Lending-Splitter/PDF-Unlabeled
```

### Import prelabeled data (Document label: None, Dataset split: Auto-split)

```text
cloud-samples-data/documentai/Custom/Lending-Splitter/JSON-Labeled
```

### Import with auto-labeling (Document label: Auto-label, Dataset split: Auto-split, Version: a trained version)

```text
cloud-samples-data/documentai/Custom/Lending-Splitter/PDF-CDS-AutoLabel
```

## Options / Props

### Custom splitter model versions

Version 1.5 supports confidence scores. To change model versions, see Manage processor versions (https://docs.cloud.google.com/document-ai/docs/manage-processor-versions).

| Model version | Description | Release channel | Release date |
|---|---|---|---|
| `pretrained-splitter-v1.5-2025-07-14` | GA model powered by the Gemini 2.5 Flash LLM. This pre-trained model can be used without prior training. It supports zero-shot splitting and classification. | Stable | July 14, 2025 |
| `pretrained-splitter-v1.6-2026-03-09` | Release candidate powered by the Gemini 3.1 Flash LLM. Note: This version does not support data residency. | Release Candidate | March 9, 2026 |
| `pretrained-splitter-v1.6-pro-2026-03-09` | Release candidate powered by the Gemini 3.1 Pro LLM. Note: This version does not support data residency. | Release Candidate | March 9, 2026 |

### Sample document types per page group

In the **Document type** dropdown, select the appropriate label for each page group:

| Page(s) | Document type |
|---|---|
| 1 | `paystub` |
| 2 | `form_w9` |
| 3 | `bank_statement` |
| 4 | `form_w2` |
| 5 & 6 | `form_1040` |

### Batch label folders (Dataset split: Auto-split)

The first folder is `cloud-samples-data/documentai/Custom/Lending-Splitter/PDF-CDS-BatchLabel/bank-statement` (PDFs of bank statements) with the **Document label** `bank_statement`. Then select **Add Another Folder** and repeat with the following paths and document labels:

| Bucket path | Document label |
|---|---|
| `cloud-samples-data/documentai/Custom/Lending-Splitter/PDF-CDS-BatchLabel/1040` | `form_1040` |
| `cloud-samples-data/documentai/Custom/Lending-Splitter/PDF-CDS-BatchLabel/w2` | `form_w2` |
| `cloud-samples-data/documentai/Custom/Lending-Splitter/PDF-CDS-BatchLabel/w9` | `form_w9` |
| `cloud-samples-data/documentai/Custom/Lending-Splitter/PDF-CDS-BatchLabel/paystub` | `paystub` |

### Required roles

To get the permissions that you need to create a custom splitter, ask your administrator to grant you the following IAM roles on your project:

- Document AI Administrator (`roles/documentai.admin`)
- Storage Admin (`roles/storage.admin`)

## Notes

- Optional batch label at import: the source imports `cloud-samples-data/documentai/Custom/Patents/PDF-CDC-BatchLabel` (unlabeled PDF documents) with **Data split** **Auto-split** (80% in the training set, 20% in the test set) and, under **Apply labels**, **Choose label**, selecting other. If training documents are organized by class in folders, set the Document label at import (Add Another Folder for more folders) instead of labeling each document manually.
- Workflow for a trained version: create the splitter, create a dataset in an empty Cloud Storage bucket, define the schema (classes), import documents, assign to training and test sets, annotate, train, evaluate, deploy, test, use. Workflow for a pretrained version: create the splitter, create a dataset, select a pretrained version (Deploy and use, Manage versions), define the schema, optionally import documents and assign test sets, optionally evaluate, test, deploy, use. Training can take several hours; pretrained versions need no training dataset.
- Minimums: 10 documents in the training and test sets with 10 instances of each label in each set; recommended at least 50 documents in each set with 50 instances of each label. More training data generally produces higher accuracy.
- A logical document is a unique type of document within a single packed PDF. The splitter only predicts the pages that make up each document and its class; the Document AI Toolbox SDK has code to physically separate each identified logical document.
- Best practice: always have a human review step after the splitting prediction and before the actual file split, because a bad split makes two documents wrong. Alternatives: use confidence scores (threshold based on historical error rates at given confidence scores) to bypass review, or route split documents to the extractor by predicted class and review the original composite when extraction is incomplete or low-confidence.
- Do not use the same bucket where your documents are stored as the dataset bucket. Dataset folders must be treated as read-only. Choose Google-managed storage, or your own storage if you need CMEK.
- Once the processor is trained, labels cannot be deleted; disable them instead. Adding a description prompt to a label improves training performance.
- Auto-labeled documents cannot be used for training or testing without marking them as labeled.
- For a Quota Increase Request (QIR) of the default processor quota, follow Request a quota adjustment (https://docs.cloud.google.com/docs/quotas/view-manage#requesting_higher_quota).
- If you want to access input files stored in a different project, you need to grant additional roles to the Document AI service agent (cross project file access setup: https://docs.cloud.google.com/document-ai/docs/setup#cross_project_file_access_setup).
- Clean up: delete the processor (and the project, if you created one only for this guide) to avoid charges; try the guide in a disposable project first.
- The source also shows Console click-paths and screenshots, omitted here.
- Source: https://docs.cloud.google.com/document-ai/docs/custom-splitter (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-classifier.md](./custom-classifier.md)
- [create-dataset.md](./create-dataset.md)
- [label-documents.md](./label-documents.md)
- [evaluate.md](./evaluate.md)
