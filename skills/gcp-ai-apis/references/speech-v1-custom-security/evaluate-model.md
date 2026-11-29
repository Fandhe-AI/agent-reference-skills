---
source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/evaluate-model
---

# Evaluate Custom Speech Models

Preview. Use the benchmarking functionality of the Cloud Speech-to-Text console to measure the accuracy of transcription models used in the V2 API, with visual benchmarking for pre-trained and Custom Speech-to-Text models by comparing Word-Error-Rate (WER) across models.

## Signature / Usage

Ground-truth benchmarking data is a Cloud Storage directory of audio files paired with same-named text files. Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/prepare-data (validation layout):

```text
├── validation_dataset
│   ├── example_1.wav
│   ├── example_1.txt
│   ├── example_2.wav
│   └── example_2.txt
```

## Notes

- Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- Before you begin: a trained custom speech model deployed using an endpoint.
- Ground-truth dataset: gather audio samples that accurately reflect the traffic the model will see in production; their aggregate duration should ideally span a minimum of 30 minutes and not exceed 10 hours. Store them in a directory of a Cloud Storage bucket and create a reasonably accurate transcription for every audio file: each audio file (such as `example_audio_1.wav`) needs a corresponding ground-truth text file (`example_audio_1.txt`).
- To run the benchmark, follow the Measure and improve accuracy guide (https://docs.cloud.google.com/speech-to-text/docs/measure-accuracy).
- Source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/evaluate-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/prepare-data

## Related

- [prepare-data.md](./prepare-data.md)
- [deploy-model.md](./deploy-model.md)
- [custom-speech-models.md](./custom-speech-models.md)
