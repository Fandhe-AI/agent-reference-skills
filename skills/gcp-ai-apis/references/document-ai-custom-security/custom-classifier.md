---
source: https://docs.cloud.google.com/document-ai/docs/custom-classifier
---

# Custom Document Classifier

Custom classifier classifies documents. Build it from the ground up with your own documents and custom classes. Its generative AI aspect allows few-shot learning and fine-tuning, which improve accuracy with fewer samples and corrections with iterative auto-labeling. Use it on documents of different types, then pass them by class to an extraction processor.

Use cases:

- Pretrained model: use the pretrained generative AI foundation model to quickly classify documents with your supplied labels.
- Fine-tuning: improve accuracy by training the generative AI foundation model on your own data and labels.
- Train a custom model: train a non-generative AI custom extractor using your own data and labels.

## Signature / Usage

The Console workflow: create a processor in the Workbench, configure the dataset, import documents, define the schema, label, assign to sets, (v1.4 only) train, deploy, evaluate and test, then use the processor. Sample import paths used in the guide:

### Import a single sample document (Data split: Unassigned)

```text
cloud-samples-data/documentai/Custom/Patents/PDF/computer_vision_20.pdf
```

### Import prelabeled data (Data split: Auto-split, 80% training / 20% test)

```text
cloud-samples-data/documentai/Custom/Patents/JSON/Classification-InventionType
```

### Batch label at import (Auto-split, apply label `other`)

```text
cloud-samples-data/documentai/Custom/Patents/PDF-CDC-BatchLabel
```

### Auto-label at import (Data split: Training, Apply labels: Auto-labeling)

```text
cloud-samples-data/documentai/Custom/Patents/PDF-CDC-AutoLabel
```

## Options / Props

### Custom classifier model versions

For best performance of confidence scores, use them with fine-tuned models.

| Model version | Description | Release channel | ML processing in US/EU | Fine-tuning in US/EU | Confidence score | Release date |
|---|---|---|---|---|---|---|
| `pretrained-classifier-v1.5-2025-08-05` | Production-ready model powered by the Gemini 2.5 Flash LLM. Also includes advanced OCR features. This pre-trained model can be used without prior training. It supports zero-shot classification and provides better support for the catch-all class. | Stable | Yes | US, EU (Preview) | Yes | August 5, 2025 |
| `pretrained-classifier-v1.6-2026-03-09` | Release candidate powered by the Gemini 3.1 Flash LLM. Note: This version does not support data residency. | Release Candidate | Yes | No | No | March 9, 2026 |
| `pretrained-classifier-v1.6-pro-2026-03-09` | Release candidate powered by the Gemini 3.1 Pro LLM. Note: This version does not support data residency. | Release Candidate | Yes | No | No | March 9, 2026 |

### Required roles

To get the permissions that you need to create a custom classifier, ask your administrator to grant you the following IAM roles on your project:

- Document AI Administrator (`roles/documentai.admin`)
- Storage Admin (`roles/storage.admin`)

## Notes

- v1.5 uses Generative AI; you can use it out of the box without training. If you're using v1.4, you must upload training and test sets to train the custom processor (training might take several hours); you may skip this step when using v1.5.
- Dataset requirements: Document AI custom processors require a minimum of one document in both the training and test sets for each document type to be labeled; the source recommends at least 10 documents for each label for best performance (for 5 labels, 50 documents to train and 50 to test). Training needs a minimum of two labels in the schema, with a recommended ten training documents and 10 test documents (minimum of 1). The guide's prelabeled and batch-label imports use **Auto-split**, which splits the documents to have 80% in the training set and 20% in the test set.
- Labels are flat and don't support child entities. When a processor is trained, labels cannot be deleted; instead, you can disable any label you don't want to use.
- If your documents are in separate folders by class, you can specify the class at import time instead of labeling manually.
- Folders for datasets must be treated as read-only. Don't change or add anything. In **Processor Details**, select **Google-managed storage**, or **I'll specify my own storage location** if you want to use your own storage to use Customer-Managed Encryption Keys (CMEK) (see `create-dataset.md`).
- Auto-labeled documents cannot be used for training or testing until marked as labeled.
- Use the label description field as a prompt that describes the label; it helps differentiate similarly written labels.
- You might also be able to get the required permissions through custom roles or other predefined roles. If you want to access input files stored in a different project, you need to grant additional roles to the Document AI service agent (cross-project file access setup: https://docs.cloud.google.com/document-ai/docs/setup#cross_project_file_access_setup).
- Clean up: to avoid incurring charges, delete the processor (**Document AI**, **My Processors**, **More actions**, **Delete processor**, enter the processor name, **Delete**); try the guide in a disposable project first.
- The Console click-path steps and screenshots in the source are omitted here.
- Source: https://docs.cloud.google.com/document-ai/docs/custom-classifier (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-splitter.md](./custom-splitter.md)
- [create-dataset.md](./create-dataset.md)
- [label-documents.md](./label-documents.md)
- [evaluate.md](./evaluate.md)
