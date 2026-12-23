---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/speech/recognizers
---

# gcloud ml speech recognizers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ml speech recognizers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml speech recognizers create - create a speech-to-text
        recognizer

SYNOPSIS
    gcloud beta ml speech recognizers create (RECOGNIZER : --location=LOCATION)
        --language-codes=[LANGUAGE_CODE,...] --model=MODEL [--async]
        [--display-name=DISPLAY_NAME]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--enable-automatic-punctuation --enable-spoken-emojis
          --enable-spoken-punctuation --enable-word-confidence
          --enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --profanity-filter --separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a recognizer with the name my-recognizer in location us-central1,
    model latest_long, and language code en-US, run:

        $ gcloud beta ml speech recognizers create my-recognizer \
            --location=us-central1 --model=latest_long \
            --language-codes=en-US \
            --project=PROJECT_ID
```

### gcloud beta ml speech recognizers delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RECOGNIZER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml speech recognizers delete - delete a Speech-to-text
        recognizer

SYNOPSIS
    gcloud beta ml speech recognizers delete (RECOGNIZER : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a recognizer with the name RECOGNIZER_ID in location us-central1,
    run:

        $ gcloud beta ml speech recognizers delete RECOGNIZER_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta ml speech recognizers describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RECOGNIZER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml speech recognizers describe - obtain details about
        Speech-to-text recognizer

SYNOPSIS
    gcloud beta ml speech recognizers describe
        (RECOGNIZER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a recognizer with the name RECOGNIZER_ID in location
    us-central1, run:

        $ gcloud beta ml speech recognizers describe RECOGNIZER_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta ml speech recognizers list

```text
NAME
    gcloud beta ml speech recognizers list - list Speech-to-text recognizers

SYNOPSIS
    gcloud beta ml speech recognizers list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all recognizers in location us-central1, run:

        $ gcloud beta ml speech recognizers list --location=us-central1
```

### gcloud beta ml speech recognizers run-batch

Adapted (not in the official docs): in this help text, the `run-batch` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml speech recognizers run-batch - get transcripts of long
        (more than 60 seconds) audio from a gcloud uri

SYNOPSIS
    gcloud beta ml speech recognizers run-batch
        [[RECOGNIZER] --location=LOCATION] --audio=AUDIO [--async]
        [--hint-boost=HINT_BOOST] [--hint-phrase-sets=[PHRASE_SET,...]]
        [--hint-phrases=[PHRASE,...]] [--language-codes=[LANGUAGE_CODE,...]]
        [--model=MODEL]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--[no-]enable-automatic-punctuation --[no-]enable-spoken-emojis
          --[no-]enable-spoken-punctuation --[no-]enable-word-confidence
          --[no-]enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --[no-]profanity-filter --[no-]separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To transcribe a long audio file gs://my-bucket/audio.wav using a recognizer
    with the name my-recognizer in location us-central1, run:

        $ gcloud beta ml speech recognizers run-batch my-recognizer \
            --location=us-central1 --audio=gs://my-bucket/audio.wav \
            --project=PROJECT_ID
```

### gcloud beta ml speech recognizers run-short

Adapted (not in the official docs): in this help text, the `run-short` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml speech recognizers run-short - get transcripts of short
        (less than 60 seconds) audio from an audio file

SYNOPSIS
    gcloud beta ml speech recognizers run-short
        [[RECOGNIZER] --location=LOCATION] --audio=AUDIO
        [--hint-boost=HINT_BOOST] [--hint-phrase-sets=[PHRASE_SET,...]]
        [--hint-phrases=[PHRASE,...]] [--language-codes=[LANGUAGE_CODE,...]]
        [--model=MODEL]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--[no-]enable-automatic-punctuation --[no-]enable-spoken-emojis
          --[no-]enable-spoken-punctuation --[no-]enable-word-confidence
          --[no-]enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --[no-]profanity-filter --[no-]separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To transcribe a short audio file audio.wav using a recognizer with the name
    my-recognizer in location us-central1, run:

        $ gcloud beta ml speech recognizers run-short my-recognizer \
            --location=us-central1 --audio=audio.wav \
            --project=PROJECT_ID
```

### gcloud beta ml speech recognizers update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RECOGNIZER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml speech recognizers update - update a Speech-to-text
        recognizer

SYNOPSIS
    gcloud beta ml speech recognizers update (RECOGNIZER : --location=LOCATION)
        [--async] [--display-name=DISPLAY_NAME]
        [--language-codes=[LANGUAGE_CODE,...]] [--model=MODEL]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--[no-]enable-automatic-punctuation --[no-]enable-spoken-emojis
          --[no-]enable-spoken-punctuation --[no-]enable-word-confidence
          --[no-]enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --[no-]profanity-filter --[no-]separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a recognizer with the name RECOGNIZER_ID in location us-central1
    to use model latest_short and language code en-US, run:

        $ gcloud beta ml speech recognizers update RECOGNIZER_ID \
            --location=us-central1 --model=latest_short \
            --language-codes=en-US \
            --project=PROJECT_ID
```

### gcloud alpha ml speech recognizers create

```text
NAME
    gcloud alpha ml speech recognizers create - create a speech-to-text
        recognizer

SYNOPSIS
    gcloud alpha ml speech recognizers create
        (RECOGNIZER : --location=LOCATION) --language-codes=[LANGUAGE_CODE,...]
        --model=MODEL [--async] [--display-name=DISPLAY_NAME]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--enable-automatic-punctuation --enable-spoken-emojis
          --enable-spoken-punctuation --enable-word-confidence
          --enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --profanity-filter --separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech recognizers delete

```text
NAME
    gcloud alpha ml speech recognizers delete - delete a Speech-to-text
        recognizer

SYNOPSIS
    gcloud alpha ml speech recognizers delete
        (RECOGNIZER : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech recognizers describe

```text
NAME
    gcloud alpha ml speech recognizers describe - obtain details about
        Speech-to-text recognizer

SYNOPSIS
    gcloud alpha ml speech recognizers describe
        (RECOGNIZER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech recognizers list

```text
NAME
    gcloud alpha ml speech recognizers list - list Speech-to-text recognizers

SYNOPSIS
    gcloud alpha ml speech recognizers list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech recognizers run-batch

```text
NAME
    gcloud alpha ml speech recognizers run-batch - get transcripts of long
        (more than 60 seconds) audio from a gcloud uri

SYNOPSIS
    gcloud alpha ml speech recognizers run-batch
        [[RECOGNIZER] --location=LOCATION] --audio=AUDIO [--async]
        [--hint-boost=HINT_BOOST] [--hint-phrase-sets=[PHRASE_SET,...]]
        [--hint-phrases=[PHRASE,...]] [--language-codes=[LANGUAGE_CODE,...]]
        [--model=MODEL]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--[no-]enable-automatic-punctuation --[no-]enable-spoken-emojis
          --[no-]enable-spoken-punctuation --[no-]enable-word-confidence
          --[no-]enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --[no-]profanity-filter --[no-]separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech recognizers run-short

```text
NAME
    gcloud alpha ml speech recognizers run-short - get transcripts of short
        (less than 60 seconds) audio from an audio file

SYNOPSIS
    gcloud alpha ml speech recognizers run-short
        [[RECOGNIZER] --location=LOCATION] --audio=AUDIO
        [--hint-boost=HINT_BOOST] [--hint-phrase-sets=[PHRASE_SET,...]]
        [--hint-phrases=[PHRASE,...]] [--language-codes=[LANGUAGE_CODE,...]]
        [--model=MODEL]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--[no-]enable-automatic-punctuation --[no-]enable-spoken-emojis
          --[no-]enable-spoken-punctuation --[no-]enable-word-confidence
          --[no-]enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --[no-]profanity-filter --[no-]separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech recognizers update

```text
NAME
    gcloud alpha ml speech recognizers update - update a Speech-to-text
        recognizer

SYNOPSIS
    gcloud alpha ml speech recognizers update
        (RECOGNIZER : --location=LOCATION) [--async]
        [--display-name=DISPLAY_NAME] [--language-codes=[LANGUAGE_CODE,...]]
        [--model=MODEL]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --encoding=ENCODING --sample-rate=SAMPLE_RATE]
        [--[no-]enable-automatic-punctuation --[no-]enable-spoken-emojis
          --[no-]enable-spoken-punctuation --[no-]enable-word-confidence
          --[no-]enable-word-time-offsets --max-alternatives=MAX_ALTERNATIVES
          --[no-]profanity-filter --[no-]separate-channel-recognition
          --max-speaker-count=MAX_SPEAKER_COUNT
          --min-speaker-count=MIN_SPEAKER_COUNT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ml speech recognizers create` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud beta ml speech recognizers create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud beta ml speech recognizers create` | `--language-codes=[LANGUAGE_CODE,...]` | REQUIRED FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud beta ml speech recognizers create` | `--model=MODEL` | REQUIRED FLAGS | Which model to use for recognition requests. |
| `gcloud beta ml speech recognizers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml speech recognizers create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Name of this recognizer as it appears in UIs. |
| `gcloud beta ml speech recognizers create` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | OPTIONAL FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud beta ml speech recognizers create` | `--encoding=ENCODING` | OPTIONAL FLAGS | Encoding format of the provided audio. |
| `gcloud beta ml speech recognizers create` | `--sample-rate=SAMPLE_RATE` | OPTIONAL FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud beta ml speech recognizers create` | `--enable-automatic-punctuation` | OPTIONAL FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud beta ml speech recognizers create` | `--enable-spoken-emojis` | OPTIONAL FLAGS | If set, adds spoken emoji formatting. |
| `gcloud beta ml speech recognizers create` | `--enable-spoken-punctuation` | OPTIONAL FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud beta ml speech recognizers create` | `--enable-word-confidence` | OPTIONAL FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud beta ml speech recognizers create` | `--enable-word-time-offsets` | OPTIONAL FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud beta ml speech recognizers create` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud beta ml speech recognizers create` | `--profanity-filter` | OPTIONAL FLAGS | If set, the server will censor profanities. |
| `gcloud beta ml speech recognizers create` | `--separate-channel-recognition` | OPTIONAL FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud beta ml speech recognizers create` | `--max-speaker-count=MAX_SPEAKER_COUNT` | OPTIONAL FLAGS | Maximum number of speakers in the conversation. |
| `gcloud beta ml speech recognizers create` | `--min-speaker-count=MIN_SPEAKER_COUNT` | OPTIONAL FLAGS | Minimum number of speakers in the conversation. |
| `gcloud beta ml speech recognizers delete` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud beta ml speech recognizers delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud beta ml speech recognizers delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml speech recognizers describe` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud beta ml speech recognizers describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud beta ml speech recognizers list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta ml speech recognizers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta ml speech recognizers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta ml speech recognizers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta ml speech recognizers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta ml speech recognizers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta ml speech recognizers run-batch` | `[RECOGNIZER]` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud beta ml speech recognizers run-batch` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud beta ml speech recognizers run-batch` | `--audio=AUDIO` | REQUIRED FLAGS | Location of the audio file to transcribe. |
| `gcloud beta ml speech recognizers run-batch` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml speech recognizers run-batch` | `--hint-boost=HINT_BOOST` | OPTIONAL FLAGS | Boost value for the phrases passed to --hint-phrases. |
| `gcloud beta ml speech recognizers run-batch` | `--hint-phrase-sets=[PHRASE_SET,...]` | OPTIONAL FLAGS | List of phrase set resource names to use for speech recognition. |
| `gcloud beta ml speech recognizers run-batch` | `--hint-phrases=[PHRASE,...]` | OPTIONAL FLAGS | List of strings containing word and phrase "hints" so that the speech recognition is more likely to recognize them. |
| `gcloud beta ml speech recognizers run-batch` | `--language-codes=[LANGUAGE_CODE,...]` | OPTIONAL FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud beta ml speech recognizers run-batch` | `--model=MODEL` | OPTIONAL FLAGS | Which model to use for recognition requests. |
| `gcloud beta ml speech recognizers run-batch` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | OPTIONAL FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud beta ml speech recognizers run-batch` | `--encoding=ENCODING` | OPTIONAL FLAGS | Encoding format of the provided audio. |
| `gcloud beta ml speech recognizers run-batch` | `--sample-rate=SAMPLE_RATE` | OPTIONAL FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud beta ml speech recognizers run-batch` | `--[no-]enable-automatic-punctuation` | OPTIONAL FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud beta ml speech recognizers run-batch` | `--[no-]enable-spoken-emojis` | OPTIONAL FLAGS | If set, adds spoken emoji formatting. |
| `gcloud beta ml speech recognizers run-batch` | `--[no-]enable-spoken-punctuation` | OPTIONAL FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud beta ml speech recognizers run-batch` | `--[no-]enable-word-confidence` | OPTIONAL FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud beta ml speech recognizers run-batch` | `--[no-]enable-word-time-offsets` | OPTIONAL FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud beta ml speech recognizers run-batch` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud beta ml speech recognizers run-batch` | `--[no-]profanity-filter` | OPTIONAL FLAGS | If set, the server will censor profanities. |
| `gcloud beta ml speech recognizers run-batch` | `--[no-]separate-channel-recognition` | OPTIONAL FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud beta ml speech recognizers run-batch` | `--max-speaker-count=MAX_SPEAKER_COUNT` | OPTIONAL FLAGS | Maximum number of speakers in the conversation. |
| `gcloud beta ml speech recognizers run-batch` | `--min-speaker-count=MIN_SPEAKER_COUNT` | OPTIONAL FLAGS | Minimum number of speakers in the conversation. |
| `gcloud beta ml speech recognizers run-short` | `[RECOGNIZER]` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud beta ml speech recognizers run-short` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud beta ml speech recognizers run-short` | `--audio=AUDIO` | REQUIRED FLAGS | Location of the audio file to transcribe. |
| `gcloud beta ml speech recognizers run-short` | `--hint-boost=HINT_BOOST` | OPTIONAL FLAGS | Boost value for the phrases passed to --hint-phrases. |
| `gcloud beta ml speech recognizers run-short` | `--hint-phrase-sets=[PHRASE_SET,...]` | OPTIONAL FLAGS | List of phrase set resource names to use for speech recognition. |
| `gcloud beta ml speech recognizers run-short` | `--hint-phrases=[PHRASE,...]` | OPTIONAL FLAGS | List of strings containing word and phrase "hints" so that the speech recognition is more likely to recognize them. |
| `gcloud beta ml speech recognizers run-short` | `--language-codes=[LANGUAGE_CODE,...]` | OPTIONAL FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud beta ml speech recognizers run-short` | `--model=MODEL` | OPTIONAL FLAGS | Which model to use for recognition requests. |
| `gcloud beta ml speech recognizers run-short` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | OPTIONAL FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud beta ml speech recognizers run-short` | `--encoding=ENCODING` | OPTIONAL FLAGS | Encoding format of the provided audio. |
| `gcloud beta ml speech recognizers run-short` | `--sample-rate=SAMPLE_RATE` | OPTIONAL FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud beta ml speech recognizers run-short` | `--[no-]enable-automatic-punctuation` | OPTIONAL FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud beta ml speech recognizers run-short` | `--[no-]enable-spoken-emojis` | OPTIONAL FLAGS | If set, adds spoken emoji formatting. |
| `gcloud beta ml speech recognizers run-short` | `--[no-]enable-spoken-punctuation` | OPTIONAL FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud beta ml speech recognizers run-short` | `--[no-]enable-word-confidence` | OPTIONAL FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud beta ml speech recognizers run-short` | `--[no-]enable-word-time-offsets` | OPTIONAL FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud beta ml speech recognizers run-short` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud beta ml speech recognizers run-short` | `--[no-]profanity-filter` | OPTIONAL FLAGS | If set, the server will censor profanities. |
| `gcloud beta ml speech recognizers run-short` | `--[no-]separate-channel-recognition` | OPTIONAL FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud beta ml speech recognizers run-short` | `--max-speaker-count=MAX_SPEAKER_COUNT` | OPTIONAL FLAGS | Maximum number of speakers in the conversation. |
| `gcloud beta ml speech recognizers run-short` | `--min-speaker-count=MIN_SPEAKER_COUNT` | OPTIONAL FLAGS | Minimum number of speakers in the conversation. |
| `gcloud beta ml speech recognizers update` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud beta ml speech recognizers update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud beta ml speech recognizers update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml speech recognizers update` | `--display-name=DISPLAY_NAME` | FLAGS | Name of this recognizer as it appears in UIs. |
| `gcloud beta ml speech recognizers update` | `--language-codes=[LANGUAGE_CODE,...]` | FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud beta ml speech recognizers update` | `--model=MODEL` | FLAGS | Which model to use for recognition requests. |
| `gcloud beta ml speech recognizers update` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud beta ml speech recognizers update` | `--encoding=ENCODING` | FLAGS | Encoding format of the provided audio. |
| `gcloud beta ml speech recognizers update` | `--sample-rate=SAMPLE_RATE` | FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud beta ml speech recognizers update` | `--[no-]enable-automatic-punctuation` | FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud beta ml speech recognizers update` | `--[no-]enable-spoken-emojis` | FLAGS | If set, adds spoken emoji formatting. |
| `gcloud beta ml speech recognizers update` | `--[no-]enable-spoken-punctuation` | FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud beta ml speech recognizers update` | `--[no-]enable-word-confidence` | FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud beta ml speech recognizers update` | `--[no-]enable-word-time-offsets` | FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud beta ml speech recognizers update` | `--max-alternatives=MAX_ALTERNATIVES` | FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud beta ml speech recognizers update` | `--[no-]profanity-filter` | FLAGS | If set, the server will censor profanities. |
| `gcloud beta ml speech recognizers update` | `--[no-]separate-channel-recognition` | FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud beta ml speech recognizers update` | `--max-speaker-count=MAX_SPEAKER_COUNT` | FLAGS | Maximum number of speakers in the conversation. |
| `gcloud beta ml speech recognizers update` | `--min-speaker-count=MIN_SPEAKER_COUNT` | FLAGS | Minimum number of speakers in the conversation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `run-batch` / `run-short` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RECOGNIZER_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ml/speech/recognizers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
