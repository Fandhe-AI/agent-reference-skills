---
source: https://docs.cloud.google.com/translate/docs/advanced/custom-translation-quickstart
---

# Create a Custom Translation Model (Console Quickstart)

Console tutorial that trains an English-to-Spanish custom translation model with AutoML Translation, using a technology-oriented software localization dataset (`en-es.tsv`), then evaluates it against the default Google NMT model and tries it in the Predict tab. Translation LLM can instead be customized with Vertex AI supervised fine-tuning (Public Preview).

## Signature / Usage

The tutorial is console-only; the dataset it imports is a TSV file of tab-separated segment pairs.

Adapted (not in the official docs): the source block shows a literal `\t` between the segments; a real tab character is used below.

```text
It's a beautiful day.	Es ist ein schöner Tag.
Tomorrow it will rain.	Morgen wird es regnen.
```

### Steps

1. Download the sample data archive (`automl-translation-data.zip`) and extract it; use the English to Spanish TSV file.
2. Datasets, Create dataset: name `tutorial_dataset`, source English (EN), target Spanish (ES).
3. Import tab: upload `en-es.tsv` to a Cloud Storage bucket in `us-central1`, Continue. Data is split automatically into training, validation and testing sets (see the Sentences tab).
4. Train tab, Start training: model name `tutorial_model`. Training can take several hours.
5. Models, `tutorial_model`, Evaluate tab: BLEU score versus the Google NMT model (closer to 100 means more similar to the reference texts).
6. Predict tab: enter English text, Translate, and compare with the Google NMT model.

## Notes

- The tutorial assumes the console uses the Cloud Translation API (not the AutoML API) to create datasets: true if the project has at least one native Cloud Translation resource or no legacy AutoML resources. With only legacy resources, upgrade first (see the upgrade page).
- Required roles (the source names them by display name): Viewer (`roles/viewer`) to view existing resources in your project, Cloud Translation API Editor (`roles/cloudtranslate.editor`) to create and manage datasets and models, and Storage Admin (`roles/storage.admin`) to upload training data to a Cloud Storage bucket. Storage Admin grants full control of objects and buckets (applied to a single bucket, only that bucket and its objects); the source lists it for this tutorial only. Cloud Storage is covered by the `gcp-storage` skill.
- The source calls the console "AutoML Translation" throughout the tutorial.
- Clean up to avoid charges: delete the model, the dataset and the `en-es.tsv` file (or the project); try the tutorial in a disposable project. The Cloud Translation Translation LLM tuning guidance is in the `gcp-agent-platform` skill.
- Snippet taken from https://docs.cloud.google.com/translate/docs/advanced/custom-translations (the tutorial page has no code of its own).
- Adapted from the official docs: the borrowed TSV example is written in the source as `It's a beautiful day.\tEs ist ein schöner Tag.` with a literal `\t`; that page defines each row as `Source segment` *tab* `Translated segment`, so a real tab character is used. The borrowed example is English to German; the tutorial itself uses an English to Spanish file.
- Deprecated: "| Feature | Deprecated date | Shutdown date | Details |" and "| AutoML Translation | September 16, 2024 | September 30, 2025 | Migrate your applications to Cloud Translation - Advanced to replicate the functionality of AutoML Translation. |" Source: https://docs.cloud.google.com/translate/automl/docs/deprecations (retrieved 2026-11-28). The deprecated product is AutoML Translation; the row's "Cloud Translation - Advanced" link points to this tutorial page (https://docs.cloud.google.com/translate/docs/advanced/custom-translation-quickstart).
- Source: https://docs.cloud.google.com/translate/docs/advanced/custom-translation-quickstart (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-translations.md](./custom-translations.md)
- [automl-upgrade.md](./automl-upgrade.md)
