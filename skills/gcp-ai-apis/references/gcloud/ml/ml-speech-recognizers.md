---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ml/speech/recognizers
---

# gcloud ml speech recognizers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha ml speech recognizers create RECOGNIZER_ID \
    --location=LOCATION \
    --language-codes=LANGUAGE_CODE \
    --model=MODEL \
    --project=PROJECT_ID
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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha ml speech recognizers delete RECOGNIZER_ID \
    --location=LOCATION \
    --project=PROJECT_ID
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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha ml speech recognizers describe RECOGNIZER_ID \
    --location=LOCATION \
    --project=PROJECT_ID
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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha ml speech recognizers list \
    --location=LOCATION \
    --project=PROJECT_ID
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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha ml speech recognizers run-batch \
    --audio=AUDIO \
    --project=PROJECT_ID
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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha ml speech recognizers run-short \
    --audio=AUDIO \
    --project=PROJECT_ID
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

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--display-name=DISPLAY_NAME`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha ml speech recognizers update RECOGNIZER_ID \
    --location=LOCATION \
    --display-name=DISPLAY_NAME \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha ml speech recognizers create` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud alpha ml speech recognizers create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud alpha ml speech recognizers create` | `--language-codes=[LANGUAGE_CODE,...]` | REQUIRED FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud alpha ml speech recognizers create` | `--model=MODEL` | REQUIRED FLAGS | Which model to use for recognition requests. |
| `gcloud alpha ml speech recognizers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha ml speech recognizers create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Name of this recognizer as it appears in UIs. |
| `gcloud alpha ml speech recognizers create` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | OPTIONAL FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers create` | `--encoding=ENCODING` | OPTIONAL FLAGS | Encoding format of the provided audio. |
| `gcloud alpha ml speech recognizers create` | `--sample-rate=SAMPLE_RATE` | OPTIONAL FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers create` | `--enable-automatic-punctuation` | OPTIONAL FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud alpha ml speech recognizers create` | `--enable-spoken-emojis` | OPTIONAL FLAGS | If set, adds spoken emoji formatting. |
| `gcloud alpha ml speech recognizers create` | `--enable-spoken-punctuation` | OPTIONAL FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud alpha ml speech recognizers create` | `--enable-word-confidence` | OPTIONAL FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud alpha ml speech recognizers create` | `--enable-word-time-offsets` | OPTIONAL FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud alpha ml speech recognizers create` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud alpha ml speech recognizers create` | `--profanity-filter` | OPTIONAL FLAGS | If set, the server will censor profanities. |
| `gcloud alpha ml speech recognizers create` | `--separate-channel-recognition` | OPTIONAL FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud alpha ml speech recognizers create` | `--max-speaker-count=MAX_SPEAKER_COUNT` | OPTIONAL FLAGS | Maximum number of speakers in the conversation. |
| `gcloud alpha ml speech recognizers create` | `--min-speaker-count=MIN_SPEAKER_COUNT` | OPTIONAL FLAGS | Minimum number of speakers in the conversation. |
| `gcloud alpha ml speech recognizers delete` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud alpha ml speech recognizers delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud alpha ml speech recognizers delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha ml speech recognizers describe` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud alpha ml speech recognizers describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud alpha ml speech recognizers list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha ml speech recognizers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha ml speech recognizers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha ml speech recognizers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha ml speech recognizers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha ml speech recognizers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha ml speech recognizers run-batch` | `[RECOGNIZER]` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud alpha ml speech recognizers run-batch` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud alpha ml speech recognizers run-batch` | `--audio=AUDIO` | REQUIRED FLAGS | Location of the audio file to transcribe. |
| `gcloud alpha ml speech recognizers run-batch` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha ml speech recognizers run-batch` | `--hint-boost=HINT_BOOST` | OPTIONAL FLAGS | Boost value for the phrases passed to --phrases. |
| `gcloud alpha ml speech recognizers run-batch` | `--hint-phrase-sets=[PHRASE_SET,...]` | OPTIONAL FLAGS | A list of phrase set resource names to use for speech recognition. |
| `gcloud alpha ml speech recognizers run-batch` | `--hint-phrases=[PHRASE,...]` | OPTIONAL FLAGS | A list of strings containing word and phrase "hints" so that the ' 'speech recognition is more likely to recognize them. |
| `gcloud alpha ml speech recognizers run-batch` | `--language-codes=[LANGUAGE_CODE,...]` | OPTIONAL FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud alpha ml speech recognizers run-batch` | `--model=MODEL` | OPTIONAL FLAGS | Which model to use for recognition requests. |
| `gcloud alpha ml speech recognizers run-batch` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | OPTIONAL FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers run-batch` | `--encoding=ENCODING` | OPTIONAL FLAGS | Encoding format of the provided audio. |
| `gcloud alpha ml speech recognizers run-batch` | `--sample-rate=SAMPLE_RATE` | OPTIONAL FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers run-batch` | `--[no-]enable-automatic-punctuation` | OPTIONAL FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud alpha ml speech recognizers run-batch` | `--[no-]enable-spoken-emojis` | OPTIONAL FLAGS | If set, adds spoken emoji formatting. |
| `gcloud alpha ml speech recognizers run-batch` | `--[no-]enable-spoken-punctuation` | OPTIONAL FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud alpha ml speech recognizers run-batch` | `--[no-]enable-word-confidence` | OPTIONAL FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud alpha ml speech recognizers run-batch` | `--[no-]enable-word-time-offsets` | OPTIONAL FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud alpha ml speech recognizers run-batch` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud alpha ml speech recognizers run-batch` | `--[no-]profanity-filter` | OPTIONAL FLAGS | If set, the server will censor profanities. |
| `gcloud alpha ml speech recognizers run-batch` | `--[no-]separate-channel-recognition` | OPTIONAL FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud alpha ml speech recognizers run-batch` | `--max-speaker-count=MAX_SPEAKER_COUNT` | OPTIONAL FLAGS | Maximum number of speakers in the conversation. |
| `gcloud alpha ml speech recognizers run-batch` | `--min-speaker-count=MIN_SPEAKER_COUNT` | OPTIONAL FLAGS | Minimum number of speakers in the conversation. |
| `gcloud alpha ml speech recognizers run-short` | `[RECOGNIZER]` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud alpha ml speech recognizers run-short` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud alpha ml speech recognizers run-short` | `--audio=AUDIO` | REQUIRED FLAGS | Location of the audio file to transcribe. |
| `gcloud alpha ml speech recognizers run-short` | `--hint-boost=HINT_BOOST` | OPTIONAL FLAGS | Boost value for the phrases passed to --phrases. |
| `gcloud alpha ml speech recognizers run-short` | `--hint-phrase-sets=[PHRASE_SET,...]` | OPTIONAL FLAGS | A list of phrase set resource names to use for speech recognition. |
| `gcloud alpha ml speech recognizers run-short` | `--hint-phrases=[PHRASE,...]` | OPTIONAL FLAGS | A list of strings containing word and phrase "hints" so that the ' 'speech recognition is more likely to recognize them. |
| `gcloud alpha ml speech recognizers run-short` | `--language-codes=[LANGUAGE_CODE,...]` | OPTIONAL FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud alpha ml speech recognizers run-short` | `--model=MODEL` | OPTIONAL FLAGS | Which model to use for recognition requests. |
| `gcloud alpha ml speech recognizers run-short` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | OPTIONAL FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers run-short` | `--encoding=ENCODING` | OPTIONAL FLAGS | Encoding format of the provided audio. |
| `gcloud alpha ml speech recognizers run-short` | `--sample-rate=SAMPLE_RATE` | OPTIONAL FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers run-short` | `--[no-]enable-automatic-punctuation` | OPTIONAL FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud alpha ml speech recognizers run-short` | `--[no-]enable-spoken-emojis` | OPTIONAL FLAGS | If set, adds spoken emoji formatting. |
| `gcloud alpha ml speech recognizers run-short` | `--[no-]enable-spoken-punctuation` | OPTIONAL FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud alpha ml speech recognizers run-short` | `--[no-]enable-word-confidence` | OPTIONAL FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud alpha ml speech recognizers run-short` | `--[no-]enable-word-time-offsets` | OPTIONAL FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud alpha ml speech recognizers run-short` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud alpha ml speech recognizers run-short` | `--[no-]profanity-filter` | OPTIONAL FLAGS | If set, the server will censor profanities. |
| `gcloud alpha ml speech recognizers run-short` | `--[no-]separate-channel-recognition` | OPTIONAL FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud alpha ml speech recognizers run-short` | `--max-speaker-count=MAX_SPEAKER_COUNT` | OPTIONAL FLAGS | Maximum number of speakers in the conversation. |
| `gcloud alpha ml speech recognizers run-short` | `--min-speaker-count=MIN_SPEAKER_COUNT` | OPTIONAL FLAGS | Minimum number of speakers in the conversation. |
| `gcloud alpha ml speech recognizers update` | `RECOGNIZER` | POSITIONAL ARGUMENTS | ID of the recognizer or fully qualified identifier for the recognizer. |
| `gcloud alpha ml speech recognizers update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the recognizer. |
| `gcloud alpha ml speech recognizers update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha ml speech recognizers update` | `--display-name=DISPLAY_NAME` | FLAGS | Name of this recognizer as it appears in UIs. |
| `gcloud alpha ml speech recognizers update` | `--language-codes=[LANGUAGE_CODE,...]` | FLAGS | Language code is one of en-US, en-GB, fr-FR. |
| `gcloud alpha ml speech recognizers update` | `--model=MODEL` | FLAGS | Which model to use for recognition requests. |
| `gcloud alpha ml speech recognizers update` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | FLAGS | Number of channels present in the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers update` | `--encoding=ENCODING` | FLAGS | Encoding format of the provided audio. |
| `gcloud alpha ml speech recognizers update` | `--sample-rate=SAMPLE_RATE` | FLAGS | Sample rate in Hertz of the audio data sent for recognition. |
| `gcloud alpha ml speech recognizers update` | `--[no-]enable-automatic-punctuation` | FLAGS | If set, adds punctuation to recognition result hypotheses. |
| `gcloud alpha ml speech recognizers update` | `--[no-]enable-spoken-emojis` | FLAGS | If set, adds spoken emoji formatting. |
| `gcloud alpha ml speech recognizers update` | `--[no-]enable-spoken-punctuation` | FLAGS | If set, replaces spoken punctuation with the corresponding symbols in the request. |
| `gcloud alpha ml speech recognizers update` | `--[no-]enable-word-confidence` | FLAGS | If set, the top result includes a list of words and the confidence for those words. |
| `gcloud alpha ml speech recognizers update` | `--[no-]enable-word-time-offsets` | FLAGS | If set, the top result includes a list of words and their timestamps. |
| `gcloud alpha ml speech recognizers update` | `--max-alternatives=MAX_ALTERNATIVES` | FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud alpha ml speech recognizers update` | `--[no-]profanity-filter` | FLAGS | If set, the server will censor profanities. |
| `gcloud alpha ml speech recognizers update` | `--[no-]separate-channel-recognition` | FLAGS | Mode for recognizing multi-channel audio using Separate Channel Recognition. |
| `gcloud alpha ml speech recognizers update` | `--max-speaker-count=MAX_SPEAKER_COUNT` | FLAGS | Maximum number of speakers in the conversation. |
| `gcloud alpha ml speech recognizers update` | `--min-speaker-count=MIN_SPEAKER_COUNT` | FLAGS | Minimum number of speakers in the conversation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha ml speech recognizers create` / `gcloud alpha ml speech recognizers delete` / `gcloud alpha ml speech recognizers describe` / `gcloud alpha ml speech recognizers list` / `gcloud alpha ml speech recognizers run-batch` / `gcloud alpha ml speech recognizers run-short` / `gcloud alpha ml speech recognizers update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha ml speech recognizers create` / `gcloud alpha ml speech recognizers delete` / `gcloud alpha ml speech recognizers run-batch` / `gcloud alpha ml speech recognizers run-short` / `gcloud alpha ml speech recognizers update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud alpha ml speech recognizers update` also passes `--display-name=DISPLAY_NAME`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ml/speech/recognizers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
