---
source: https://docs.cloud.google.com/document-ai/docs/custom-extractor-overview
---

# Custom Extractor Overview

Custom extractor extracts entities from documents of a particular type, for example the items in a menu or the name and contact information from a resume. It lets Document AI users build custom entity extraction for new document types for which no pre-trained processors are available. It combines layout-aware deep learning models (for generative AI and custom models) and template-based models.

## Signature / Usage

### Sample datasets for custom extractors

Snippet taken from https://docs.cloud.google.com/document-ai/docs/create-dataset (this page has no code block of its own): the public sample datasets hold pre-labeled and unlabeled sample `Document` JSON files that can be used for up-training or custom extractors depending on the document type.

```text
gs://cloud-samples-data/documentai/Custom/
gs://cloud-samples-data/documentai/Custom/1040/
gs://cloud-samples-data/documentai/Custom/Invoices/
gs://cloud-samples-data/documentai/Custom/Patents/
gs://cloud-samples-data/documentai/Custom/Procurement-Splitter/
gs://cloud-samples-data/documentai/Custom/W2-redacted/
gs://cloud-samples-data/documentai/Custom/W2/
gs://cloud-samples-data/documentai/Custom/W9/
```

### Configure processor grounding (Preview, v1beta3)

In generative AI, grounding is the ability to connect model output to verifiable sources of information; it helps ensure that the model extracts information only from the provided document rather than relying solely on its internal training weights. A grounding override is set when training a new processor version. Replace `DISPLAY_NAME`, `GROUNDING_TYPE` (`OCR_RELAXED` or `HARD`), `LOCATION`, `PROJECT_ID`, `PROCESSOR_ID` and `SOURCE_PROCESSOR_VERSION`.

Snippet taken from https://docs.cloud.google.com/document-ai/docs/ce-grounding

Adapted (not in the official docs): removed the `-v` flag, which prints the request headers, including the `Authorization: Bearer` access token, to stderr, and the trailing comma after `"learning_rate_multiplier": 1`, which is not valid JSON.

```console
   curl -X POST -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
         -H "Content-Type: application/json" \
         "https://documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions:train" \
         -d '{
         "processor_version": {
            "display_name": "DISPLAY_NAME"
         },
         "processor_version_overrides": {
            "grounding_settings": {
               "grounding_type": "GROUNDING_TYPE"
            }
         },
         "base_processor_version": "projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/SOURCE_PROCESSOR_VERSION",
         "foundation_model_tuning_options": {
            "train_steps": 4,
            "learning_rate_multiplier": 1
         }
      }'
```

## Options / Props

### Grounding types (Preview)

| Grounding type | API value | Description |
|---|---|---|
| Hard | `HARD` | Requires an exact match with OCR text (default). |
| OCR Relaxed | `OCR_RELAXED` | Allows minor discrepancies between LLM output and OCR text. |

### Which training method should I use?

Custom extractor supports a wide range of use cases with three different modes.

| Training method | | Document examples | Document layout variation | Free form text or paragraphs | Number of training documents for production-ready quality, depending on variability |
|---|---|---|---|---|---|
| Fine tune and foundation model (generative AI). | | Contract, terms of service, invoice, bank statement, bill of lading, payslips. | High to Low (preferred). | High. | Medium: 0-50+ documents. |
| Custom model. | Model. | Similar forms with layout variation across years or vendors (for example, W9). | Low to medium. | Low. | High: 10-100+ documents. |
| Custom model. | Template. | Tax forms with a fixed layout (for example, Forms 941 and 709). | None. | Low. | Low (3 documents). |

Because foundation models typically require fewer training documents, they're recommended as the first option for all variable layouts.

## Notes

- In the source table, the first row's "Training method" cell spans both method columns; it is shown with an empty second cell here.
- The confidence score communicates how strongly your model associates each entity with the predicted value. It is between zero and one; the closer to one, the higher the model's confidence that the value corresponds to the entity. It lets you trigger manual review of individual entities when the value is low (for example, "Hello, world!" versus "HeIIo vvorld!"), set thresholds for which predictions are used, and pick the optimal confidence threshold (see `evaluate.md`).
- For the steps to create a custom extraction processor, the source links to https://docs.cloud.google.com/document-ai/docs/ce-mechanisms#create_a_processor.
- The grounding overrides API is available in preview for `v1beta3` only. The feature is subject to the "Pre-GA Offerings Terms"; Pre-GA products are available "as is" and might have limited support. In the console, grounding is set under **Overrides** > **Grounding type** when you fine-tune a processor.
- Source inconsistency: the guide says "This product is in private preview. You need to be on the allowlist to use this product.", while the release notes (November 30, 2026, https://docs.cloud.google.com/document-ai/docs/release-notes) announce configurable grounding options in Preview.
- The GA version `pretrained-foundation-model-v3.1-lite-2026-10-08` doesn't support fine-tuning; check which source versions support fine-tuning in https://docs.cloud.google.com/document-ai/docs/ce-with-genai.
- Corrected from the official docs: the source command starts `curl -X POST -v` and its body has `"learning_rate_multiplier": 1,` followed by `}`; the `-v` flag and the trailing comma are removed.
- Source: https://docs.cloud.google.com/document-ai/docs/ce-grounding (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/document-ai/docs/custom-extractor-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-dataset.md](./create-dataset.md)
- [label-documents.md](./label-documents.md)
- [evaluate.md](./evaluate.md)
- [custom-classifier.md](./custom-classifier.md)
- [custom-splitter.md](./custom-splitter.md)
