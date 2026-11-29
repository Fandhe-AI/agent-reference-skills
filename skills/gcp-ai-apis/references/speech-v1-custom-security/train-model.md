---
source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/train-model
---

# Train and Manage Custom Speech Models

Preview. Create, list and delete Custom Speech-to-Text models without code (the source says "Using the API, without any code"); the steps are in the **Custom Models** section of **Speech** in the Google Cloud console. The managed service provisions compute, runs the training application and deletes the compute resources after the job.

## Signature / Usage

The training dataset is a Cloud Storage directory; the data preparation page shows this layout. Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/prepare-data

```text
├── training_dataset
│   ├── example_1.wav
│   ├── example_1.txt
│   ├── example_2.wav
│   ├── example_2.txt
│   ├── example_3.wav (Note: Audio only instance, without corresponding text)
│   └── example_4.wav (Note: Audio only instance, without corresponding text)
```

## Notes

- Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- Create a custom model: enter a **Model name** (used for display and referenced in your API requests and the Speech console), a **Description**, the **Base model** best suited to your use case, the transcription **Language** and the **Region** in which training takes place. Then select a **training dataset** and a **validation dataset**, each a valid Cloud Storage directory URI that contains only audio and text files and meets the training or validation dataset requirements, and click **Create** to start training.
- If not enough audio hours are indexed or the files do not follow the guidelines, the training job fails.
- Training jobs can be queued behind other jobs and can take anywhere from a couple of hours to a few days depending on dataset size. After training, the model state is flagged **Active**.
- Delete: make sure no traffic is routed to the model through any endpoint, because deleting it stops it from serving requests. Deleting (**Models** tab, expand options, **Delete**) removes the model along with all of its endpoints, and it no longer serves any traffic. Try deletion in a disposable project first.
- The **Models** tab lists all models, including those training, active and deleting.
- Screenshots are omitted; the source has no code for this page.
- Source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/train-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/prepare-data

## Related

- [prepare-data.md](./prepare-data.md)
- [deploy-model.md](./deploy-model.md)
- [use-model.md](./use-model.md)
- [evaluate-model.md](./evaluate-model.md)
