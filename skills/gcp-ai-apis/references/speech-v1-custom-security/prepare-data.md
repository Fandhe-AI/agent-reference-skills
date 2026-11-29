---
source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/prepare-data
---

# Prepare Data for Custom Speech Models

Preview. How to prepare audio and text data in Cloud Storage for fine-tuning a Custom Speech-to-Text model. Training data should be diverse and representative of production audio, including noise and unusual vocabulary.

## Signature / Usage

### Training directory layout

```text
├── training_dataset
│   ├── example_1.wav
│   ├── example_1.txt
│   ├── example_2.wav
│   ├── example_2.txt
│   ├── example_3.wav (Note: Audio only instance, without corresponding text)
│   └── example_4.wav (Note: Audio only instance, without corresponding text)
```

### Validation directory layout

```text
├── validation_dataset
│   ├── example_1.wav
│   ├── example_1.txt
│   ├── example_2.wav
│   └── example_2.txt
```

## Notes

- Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- Training data: minimum 100 audio-hours, audio-only or with the corresponding text transcript as ground-truth. All training files go under the same directory without nested folders; transcriptions are optional (no timestamps are required). The cumulative audio length must be longer than 100 hours, otherwise the training job fails.
- Validation data: a separate dataset of at least 10 audio-hours with ground-truth transcripts, in one directory named `validation_dataset` without nested folders. Each validation audio should not be longer than 30 seconds; provide a ground-truth transcription for each audio file in a separate TXT file in the same directory.
- File formats (training and validation): `.wav` for audio files in LINEAR16 encoding and `.txt` for text files, if available. Avoid non-ASCII characters in filenames. Each transcription is a separate TXT file with the same name as its WAV file (for example `my_file_1.wav`, `my_file_1.txt`); only one transcription file per audio file.
- Layout: create two subdirectories, `training_dataset` and `validation_dataset`, in the Cloud Storage bucket of your choice, then upload the audio and text files following the ground-truth annotation guidelines.
- Annotation, numbers: transcribe cardinals and ordinals only in digits ("fifty two cards" becomes "52 cards").
- Annotation, currency and units: transcribe them as commonly written in the transcription locale; abbreviate all units that follow numeric values; if context makes clear that a number refers to currency or time, format it as such.
- Annotation, date and time: use the common form for the transcription language; write times in `hh:mm` format when possible.
- Annotation, addresses: use full names of locations, roads and states (with abbreviations when explicitly spoken); separate entities and locations with a comma.
- Annotation, proper names and accents: use the official spelling and punctuation; if a personal name has multiple spellings and context does not help, use the most frequent spelling.
- Annotation, brand, product names and media titles: as officially formatted and most commonly written.
- Annotation, interjections: transcribe laughter or other non-speech vocalizations with up to three syllables ("ha ha ha ha ha" becomes "hahaha"); ignore laughter included within speech.
- Annotation, multiple speakers: do not separate them with speaker tags, because diarization is generally not supported.
- Before you begin: sign up for a Google Cloud account, create a project, enable the Cloud Speech-to-Text API, and create a Cloud Storage bucket if you have none.
- The source's second layout list item says "validation_dataset subdirectory to store all your training files"; the validation files go in `validation_dataset`.
- Source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/prepare-data (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-speech-models.md](./custom-speech-models.md)
- [train-model.md](./train-model.md)
- [evaluate-model.md](./evaluate-model.md)
