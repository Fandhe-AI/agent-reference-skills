---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/speech/recognize
---

# gcloud ml speech recognize

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ml speech recognize

Adapted (not in the official docs): in this help text, the `recognize` example names the target project with the `PROJECT_ID` placeholder; the second example passes `--sample-rate=16000` instead of `2200`, which is not a sample rate that `OGG_OPUS` supports (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml speech recognize - get transcripts of short
        (less than 60 seconds) audio from an audio file

SYNOPSIS
    gcloud ml speech recognize AUDIO --language-code=LANGUAGE_CODE
        [--enable-automatic-punctuation]
        [--encoding=ENCODING; default="encoding-unspecified"]
        [--filter-profanity] [--hints=[HINT,...]] [--include-word-time-offsets]
        [--max-alternatives=MAX_ALTERNATIVES; default=1] [--model=MODEL]
        [--sample-rate=SAMPLE_RATE]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --separate-channel-recognition] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get a transcript of an audio file that is less than 60 seconds. You can use
    an audio file that is on your local drive or a Google Cloud Storage URL.

    If the audio is longer than 60 seconds, you will get an error. Please use
    gcloud ml speech recognize-long-running instead.

EXAMPLES
    To get a transcript of an audio file 'my-recording.wav':

        $ gcloud ml speech recognize 'my-recording.wav' --language-code=en-US \
            --project=PROJECT_ID

    To get a transcript of an audio file in bucket 'gs://bucket/myaudio' with a
    custom sampling rate and encoding that uses hints and filters profanity:

        $ gcloud ml speech recognize 'gs://bucket/myaudio' \
          --language-code=es-ES --sample-rate=16000 --hints=Bueno \
          --encoding=OGG_OPUS --filter-profanity \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AUDIO
        The location of the audio file to transcribe. Must be a local path or a
        Google Cloud Storage URL (in the format gs://bucket/object).

REQUIRED FLAGS
     --language-code=LANGUAGE_CODE
        The language of the supplied audio as a BCP-47
        (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example:
        "en-US". See https://cloud.google.com/speech/docs/languages for a list
        of the currently supported language codes.

OPTIONAL FLAGS
     --enable-automatic-punctuation
        Adds punctuation to recognition result hypotheses.

     --encoding=ENCODING; default="encoding-unspecified"
        The type of encoding of the file. Required if the file format is not
        WAV or FLAC. ENCODING must be one of: alaw, amr, amr-wb,
        encoding-unspecified, flac, linear16, mp3, mulaw, ogg-opus,
        speex-with-header-byte, webm-opus.

     --filter-profanity
        If True, the server will attempt to filter out profanities, replacing
        all but the initial character in each filtered word with asterisks,
        e.g. f***.

     --hints=[HINT,...]
        A list of strings containing word and phrase "hints" so that the speech
        recognition is more likely to recognize them. This can be used to
        improve the accuracy for specific words and phrases, for example, if
        specific commands are typically spoken by the user. This can also be
        used to add additional words to the vocabulary of the recognizer. See
        https://cloud.google.com/speech/limits#content.

     --include-word-time-offsets
        If True, the top result includes a list of words with the start and end
        time offsets (timestamps) for those words. If False, no word-level time
        offset information is returned.

     --max-alternatives=MAX_ALTERNATIVES; default=1
        Maximum number of recognition hypotheses to be returned. The server may
        return fewer than max_alternatives. Valid values are 0-30. A value of 0
        or 1 will return a maximum of one.

     --model=MODEL
        Select the model best suited to your domain to get best results. If you
        do not explicitly specify a model, Speech-to-Text will auto-select a
        model based on your other specified parameters. Some models are premium
        and cost more than standard models (although you can reduce the price
        by opting into
        https://cloud.google.com/speech-to-text/docs/data-logging). MODEL must
        be one of:

         command_and_search
            short queries such as voice commands or voice search.
         default
            audio that is not one of the specific audio models. For example,
            long-form audio. Ideally the audio is high-fidelity, recorded at a
            16khz or greater sampling rate.
         latest_long
            Use this model for any kind of long form content such as media or
            spontaneous speech and conversations. Consider using this model in
            place of the video model, especially if the video model is not
            available in your target language. You can also use this in place
            of the default model.
         latest_short
            Use this model for short utterances that are a few seconds in
            length. It is useful for trying to capture commands or other single
            shot directed speech use cases. Consider using this model instead
            of the command and search model.
         medical_conversation
            Best for audio that originated from a conversation between a
            medical provider and patient.
         medical_dictation
            Best for audio that originated from dictation notes by a medical
            provider.
         phone_call
            audio that originated from a phone call (typically recorded at an
            8khz sampling rate).
         phone_call_enhanced
            audio that originated from a phone call (typically recorded at an
            8khz sampling rate). This is a premium model and can produce better
            results but costs more than the standard rate.
         telephony
            Improved version of the "phone_call" model, best for audio that
            originated from a phone call, typically recorded at an 8kHz
            sampling rate.
         telephony_short
            Dedicated version of the modern "telephony" model for short or even
            single-word utterances for audio that originated from a phone call,
            typically recorded at an 8kHz sampling rate.
         video_enhanced
            audio that originated from video or includes multiple speakers.
            Ideally the audio is recorded at a 16khz or greater sampling rate.
            This is a premium model that costs more than the standard rate.

     --sample-rate=SAMPLE_RATE
        The sample rate in Hertz. For best results, set the sampling rate of
        the audio source to 16000 Hz. If that's not possible, use the native
        sample rate of the audio source (instead of re-sampling).

     Audio channel settings.

     --audio-channel-count=AUDIO_CHANNEL_COUNT
        The number of channels in the input audio data. Set this for
        separate-channel-recognition. Valid values are: 1)LINEAR16 and FLAC are
        1-8 2)OGG_OPUS are 1-254 3) MULAW, AMR, AMR_WB and
        SPEEX_WITH_HEADER_BYTE is only 1.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --separate-channel-recognition
        Recognition result will contain a channel_tag field to state which
        channel that result belongs to. If this is not true, only the first
        channel will be recognized.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the speech/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/speech-to-text/docs/quickstart-protocol

NOTES
    These variants are also available:

        $ gcloud alpha ml speech recognize

        $ gcloud beta ml speech recognize
```

### gcloud beta ml speech recognize

```text
NAME
    gcloud beta ml speech recognize - get transcripts of short
        (less than 60 seconds) audio from an audio file

SYNOPSIS
    gcloud beta ml speech recognize AUDIO --language-code=LANGUAGE_CODE
        [--additional-language-codes=[LANGUAGE_CODE,...]]
        [--enable-automatic-punctuation]
        [--encoding=ENCODING; default="encoding-unspecified"]
        [--filter-profanity] [--hints=[HINT,...]] [--include-word-confidence]
        [--include-word-time-offsets]
        [--max-alternatives=MAX_ALTERNATIVES; default=1] [--model=MODEL]
        [--sample-rate=SAMPLE_RATE]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --separate-channel-recognition]
        [--enable-speaker-diarization
          : --max-diarization-speaker-count=MAX_DIARIZATION_SPEAKER_COUNT
          --min-diarization-speaker-count=MIN_DIARIZATION_SPEAKER_COUNT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml speech recognize

```text
NAME
    gcloud alpha ml speech recognize - get transcripts of short
        (less than 60 seconds) audio from an audio file

SYNOPSIS
    gcloud alpha ml speech recognize AUDIO --language-code=LANGUAGE_CODE
        [--additional-language-codes=[LANGUAGE_CODE,...]]
        [--enable-automatic-punctuation]
        [--encoding=ENCODING; default="encoding-unspecified"]
        [--filter-profanity] [--hints=[HINT,...]] [--include-word-confidence]
        [--include-word-time-offsets]
        [--max-alternatives=MAX_ALTERNATIVES; default=1] [--model=MODEL]
        [--sample-rate=SAMPLE_RATE]
        [--audio-channel-count=AUDIO_CHANNEL_COUNT
          --separate-channel-recognition]
        [--audio-topic=AUDIO_TOPIC --interaction-type=INTERACTION_TYPE
          --microphone-distance=MICROPHONE_DISTANCE --naics-code=NAICS_CODE
          --original-media-type=ORIGINAL_MEDIA_TYPE
          --original-mime-type=ORIGINAL_MIME_TYPE
          --recording-device-name=RECORDING_DEVICE_NAME
          --recording-device-type=RECORDING_DEVICE_TYPE]
        [--enable-speaker-diarization
          : --max-diarization-speaker-count=MAX_DIARIZATION_SPEAKER_COUNT
          --min-diarization-speaker-count=MIN_DIARIZATION_SPEAKER_COUNT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ml speech recognize` | `AUDIO` | POSITIONAL ARGUMENTS | The location of the audio file to transcribe. |
| `gcloud ml speech recognize` | `--language-code=LANGUAGE_CODE` | REQUIRED FLAGS | The language of the supplied audio as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. |
| `gcloud ml speech recognize` | `--enable-automatic-punctuation` | OPTIONAL FLAGS | Adds punctuation to recognition result hypotheses. |
| `gcloud ml speech recognize` | `--encoding=ENCODING` | OPTIONAL FLAGS | The type of encoding of the file. Default: "encoding-unspecified". |
| `gcloud ml speech recognize` | `--filter-profanity` | OPTIONAL FLAGS | If True, the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks, e.g. f\*\*\*. |
| `gcloud ml speech recognize` | `--hints=[HINT,...]` | OPTIONAL FLAGS | A list of strings containing word and phrase "hints" so that the speech recognition is more likely to recognize them. |
| `gcloud ml speech recognize` | `--include-word-time-offsets` | OPTIONAL FLAGS | If True, the top result includes a list of words with the start and end time offsets (timestamps) for those words. |
| `gcloud ml speech recognize` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. Default: 1. |
| `gcloud ml speech recognize` | `--model=MODEL` | OPTIONAL FLAGS | Select the model best suited to your domain to get best results. |
| `gcloud ml speech recognize` | `--sample-rate=SAMPLE_RATE` | OPTIONAL FLAGS | The sample rate in Hertz. |
| `gcloud ml speech recognize` | `--audio-channel-count=AUDIO_CHANNEL_COUNT` | OPTIONAL FLAGS | The number of channels in the input audio data. |
| `gcloud ml speech recognize` | `--separate-channel-recognition` | OPTIONAL FLAGS | Recognition result will contain a channel\_tag field to state which channel that result belongs to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `recognize` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above is verbatim except the corrected value): the second example of `gcloud ml speech recognize` writes `--sample-rate=2200` together with `--encoding=OGG_OPUS`. The Speech-to-Text encoding page says of `OGG_OPUS` "Sample rate must be one of 8000 Hz, 12000 Hz, 16000 Hz, 24000 Hz, or 48000 Hz" (https://docs.cloud.google.com/speech-to-text/docs/encoding, retrieved 2026-11-28); the example uses 16000. Set the sample rate of your audio.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/speech/recognize (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
