---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/video
---

# gcloud ml video

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ml video detect-explicit-content

Adapted (not in the official docs): in this help text, the `detect-explicit-content` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml video detect-explicit-content - detect explicit content in videos

SYNOPSIS
    gcloud ml video detect-explicit-content INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Detect adult content within a video. Adult content is content generally
    appropriate for 18 years of age and older, including but not limited to
    nudity, sexual activities, and pornography (including cartoons or anime).

    The response includes a bucketized likelihood value, from VERY_UNLIKELY to
    VERY_LIKELY. When Explicit Content Detection evaluates a video, it does so
    on a per-frame basis and considers visual content only (not audio).

EXAMPLES
    To detect explicit content in a video file named
    'gs://my_bucket/input_file.mp4', run the following command.:

        $ gcloud ml video detect-explicit-content \
            gs://my_bucket/input_file.mp4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INPUT_PATH
        Path to the video to be analyzed. Must be a local path or a Google
        Cloud Storage URI.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --output-uri=OUTPUT_URI
        Location to which the results should be written. Must be a Google Cloud
        Storage URI.

     --region=REGION
        Optional Cloud region where annotation should take place. If no region
        is specified, a region will be determined based on video file location.
        REGION must be one of: asia-east1, europe-west1, us-east1, us-west1.

     --segments=[SEGMENTS,...]
        Segments from the video which you want to analyze (by default, the
        entire video will be treated as one segment). Must be in the format
        START1:END1[,START2:END2,...] (inclusive). START and END of segments
        must be a properly formatted duration string of the form HhMmSs where:

            *  H is the number of hours from beginning of video
            *  M is the number of minutes from the beginning of video
            *  S is the number of seconds from the beginning of the video

        H, M and S can be specified as ints or floats for fractional units (to
        microsecond resolution). Unit chars (e.g. h, m or s) are required.
        Microseconds can be specified using fractional seconds e.g. 0.000569s
        == 569 microseconds.

        Examples:

        0s:23.554048s,24s:29.528064s

        0:1m40s,3m50s:5m10.232265s

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the videointelligence/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/video-intelligence/docs/

NOTES
    These variants are also available:

        $ gcloud alpha ml video detect-explicit-content

        $ gcloud beta ml video detect-explicit-content
```

### gcloud ml video detect-labels

Adapted (not in the official docs): in this help text, the `detect-labels` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml video detect-labels - detect general labels for videos

SYNOPSIS
    gcloud ml video detect-labels INPUT_PATH [--async]
        [--detection-mode=DETECTION_MODE; default="shot"]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Detect general categories in videos, such as modes of transportation or
    animals. Use the --detection-mode flag to control whether labels are
    detected for shots, frames, or both.

EXAMPLES
    To detect labels in video file 'gs://my_bucket/input_file.mp4':

        $ gcloud ml video detect-labels gs://my_bucket/input_file.mp4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INPUT_PATH
        Path to the video to be analyzed. Must be a local path or a Google
        Cloud Storage URI.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --detection-mode=DETECTION_MODE; default="shot"
        The mode of label detection requested. DETECTION_MODE must be one of:

         frame
            Detect labels at the per-frame level.
         shot
            Detect labels at the per-shot level.
         shot-and-frame
            Detect labels at both the per-shot and per-frame level.

     --output-uri=OUTPUT_URI
        Location to which the results should be written. Must be a Google Cloud
        Storage URI.

     --region=REGION
        Optional Cloud region where annotation should take place. If no region
        is specified, a region will be determined based on video file location.
        REGION must be one of: asia-east1, europe-west1, us-east1, us-west1.

     --segments=[SEGMENTS,...]
        Segments from the video which you want to analyze (by default, the
        entire video will be treated as one segment). Must be in the format
        START1:END1[,START2:END2,...] (inclusive). START and END of segments
        must be a properly formatted duration string of the form HhMmSs where:

            *  H is the number of hours from beginning of video
            *  M is the number of minutes from the beginning of video
            *  S is the number of seconds from the beginning of the video

        H, M and S can be specified as ints or floats for fractional units (to
        microsecond resolution). Unit chars (e.g. h, m or s) are required.
        Microseconds can be specified using fractional seconds e.g. 0.000569s
        == 569 microseconds.

        Examples:

        0s:23.554048s,24s:29.528064s

        0:1m40s,3m50s:5m10.232265s

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the videointelligence/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/video-intelligence/docs/

NOTES
    These variants are also available:

        $ gcloud alpha ml video detect-labels

        $ gcloud beta ml video detect-labels
```

### gcloud ml video detect-shot-changes

Adapted (not in the official docs): in this help text, the `detect-shot-changes` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ml video detect-shot-changes - detect shot changes in videos

SYNOPSIS
    gcloud ml video detect-shot-changes INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Detect when the shot changes in a video.

EXAMPLES
    To detect shot changes in a video file named
    'gs://my_bucket/input_file.mp4', run the following command:

        $ gcloud ml video detect-shot-changes gs://my_bucket/input_file.mp4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INPUT_PATH
        Path to the video to be analyzed. Must be a local path or a Google
        Cloud Storage URI.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --output-uri=OUTPUT_URI
        Location to which the results should be written. Must be a Google Cloud
        Storage URI.

     --region=REGION
        Optional Cloud region where annotation should take place. If no region
        is specified, a region will be determined based on video file location.
        REGION must be one of: asia-east1, europe-west1, us-east1, us-west1.

     --segments=[SEGMENTS,...]
        Segments from the video which you want to analyze (by default, the
        entire video will be treated as one segment). Must be in the format
        START1:END1[,START2:END2,...] (inclusive). START and END of segments
        must be a properly formatted duration string of the form HhMmSs where:

            *  H is the number of hours from beginning of video
            *  M is the number of minutes from the beginning of video
            *  S is the number of seconds from the beginning of the video

        H, M and S can be specified as ints or floats for fractional units (to
        microsecond resolution). Unit chars (e.g. h, m or s) are required.
        Microseconds can be specified using fractional seconds e.g. 0.000569s
        == 569 microseconds.

        Examples:

        0s:23.554048s,24s:29.528064s

        0:1m40s,3m50s:5m10.232265s

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the videointelligence/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/video-intelligence/docs/

NOTES
    These variants are also available:

        $ gcloud alpha ml video detect-shot-changes

        $ gcloud beta ml video detect-shot-changes
```

### gcloud ml video operations describe

```text
NAME
    gcloud ml video operations describe - get description of a long-running
        video analysis operation

SYNOPSIS
    gcloud ml video operations describe (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get information about a long-running video analysis operation.

EXAMPLES
    To get information about a long-running operation with name
    'projects/my-project/locations/us-east1/operations/123', run the following
    command:

        $ gcloud ml video operations describe \
            projects/my-project/locations/us-east1/operations/123

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the operation.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the videointelligence/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/video-intelligence/docs/

NOTES
    These variants are also available:

        $ gcloud alpha ml video operations describe

        $ gcloud beta ml video operations describe
```

### gcloud ml video operations wait

```text
NAME
    gcloud ml video operations wait - poll long-running video analysis
        operation until it completes

SYNOPSIS
    gcloud ml video operations wait (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Poll a long-running video analysis operation until it completes. When the
    operation is complete, this command will display the results of the
    analysis.

EXAMPLES
    To poll a long-running video analysis operation named
    'projects/my-project/locations/us-east1/operations/123' until it completes,
    run the following:

        $ gcloud ml video operations wait \
            projects/my-project/locations/us-east1/operations/123

POSITIONAL ARGUMENTS
     Operation resource - ID for the operation to poll until complete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the operation.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the videointelligence/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/video-intelligence/docs/

NOTES
    These variants are also available:

        $ gcloud alpha ml video operations wait

        $ gcloud beta ml video operations wait
```

### gcloud beta ml video detect-explicit-content

```text
NAME
    gcloud beta ml video detect-explicit-content - detect explicit content in
        videos

SYNOPSIS
    gcloud beta ml video detect-explicit-content INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml video detect-labels

```text
NAME
    gcloud beta ml video detect-labels - detect general labels for videos

SYNOPSIS
    gcloud beta ml video detect-labels INPUT_PATH [--async]
        [--detection-mode=DETECTION_MODE; default="shot"]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml video detect-object

Adapted (not in the official docs): in this help text, the `detect-object` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml video detect-object - detect and track objects in a video

SYNOPSIS
    gcloud beta ml video detect-object INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To detect and track objects in video file 'gs://my_bucket/input_file.mp4':

        $ gcloud beta ml video detect-object gs://my_bucket/input_file.mp4 \
            --project=PROJECT_ID
```

### gcloud beta ml video detect-shot-changes

```text
NAME
    gcloud beta ml video detect-shot-changes - detect shot changes in videos

SYNOPSIS
    gcloud beta ml video detect-shot-changes INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml video detect-text

Adapted (not in the official docs): in this help text, the `detect-text` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml video detect-text - detect text in videos

SYNOPSIS
    gcloud beta ml video detect-text INPUT_PATH [--async]
        [--language-hints=[LANGUAGE_HINTS,...]] [--output-uri=OUTPUT_URI]
        [--region=REGION] [--segments=[SEGMENTS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To detect text in video file 'gs://my_bucket/input_file.mp4':

        $ gcloud beta ml video detect-text gs://my_bucket/input_file.mp4 \
            --project=PROJECT_ID
```

### gcloud beta ml video operations describe

```text
NAME
    gcloud beta ml video operations describe - get description of a
        long-running video analysis operation

SYNOPSIS
    gcloud beta ml video operations describe (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml video operations wait

```text
NAME
    gcloud beta ml video operations wait - poll long-running video analysis
        operation until it completes

SYNOPSIS
    gcloud beta ml video operations wait (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ml video transcribe-speech

Adapted (not in the official docs): in this help text, the `transcribe-speech` example names the target project with the `PROJECT_ID` placeholder; the `transcribe-speech` example passes the required `--language-code` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ml video transcribe-speech - transcribe speech in a video

SYNOPSIS
    gcloud beta ml video transcribe-speech INPUT_PATH
        --language-code=LANGUAGE_CODE [--async]
        [--audio-tracks=[AUDIO_TRACKS,...]]
        [--diarization-speaker-count=DIARIZATION_SPEAKER_COUNT]
        [--enable-automatic-punctuation] [--enable-speaker-diarization]
        [--enable-word-confidence] [--filter-profanity] [--hints=[HINTS,...]]
        [--max-alternatives=MAX_ALTERNATIVES] [--output-uri=OUTPUT_URI]
        [--region=REGION] [--segments=[SEGMENTS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To transcribe speech in video file 'gs://my_bucket/input_file.mp4':

        $ gcloud beta ml video transcribe-speech \
            gs://my_bucket/input_file.mp4 --language-code=en-US \
            --project=PROJECT_ID
```

### gcloud alpha ml video detect-explicit-content

```text
NAME
    gcloud alpha ml video detect-explicit-content - detect explicit content in
        videos

SYNOPSIS
    gcloud alpha ml video detect-explicit-content INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml video detect-labels

```text
NAME
    gcloud alpha ml video detect-labels - detect general labels for videos

SYNOPSIS
    gcloud alpha ml video detect-labels INPUT_PATH [--async]
        [--detection-mode=DETECTION_MODE; default="shot"]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml video detect-object

```text
NAME
    gcloud alpha ml video detect-object - detect and track objects in a video

SYNOPSIS
    gcloud alpha ml video detect-object INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml video detect-shot-changes

```text
NAME
    gcloud alpha ml video detect-shot-changes - detect shot changes in videos

SYNOPSIS
    gcloud alpha ml video detect-shot-changes INPUT_PATH [--async]
        [--output-uri=OUTPUT_URI] [--region=REGION] [--segments=[SEGMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml video detect-text

```text
NAME
    gcloud alpha ml video detect-text - detect text in videos

SYNOPSIS
    gcloud alpha ml video detect-text INPUT_PATH [--async]
        [--language-hints=[LANGUAGE_HINTS,...]] [--output-uri=OUTPUT_URI]
        [--region=REGION] [--segments=[SEGMENTS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml video operations describe

```text
NAME
    gcloud alpha ml video operations describe - get description of a
        long-running video analysis operation

SYNOPSIS
    gcloud alpha ml video operations describe (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml video operations wait

```text
NAME
    gcloud alpha ml video operations wait - poll long-running video analysis
        operation until it completes

SYNOPSIS
    gcloud alpha ml video operations wait (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ml video transcribe-speech

```text
NAME
    gcloud alpha ml video transcribe-speech - transcribe speech in a video

SYNOPSIS
    gcloud alpha ml video transcribe-speech INPUT_PATH
        --language-code=LANGUAGE_CODE [--async]
        [--audio-tracks=[AUDIO_TRACKS,...]]
        [--diarization-speaker-count=DIARIZATION_SPEAKER_COUNT]
        [--enable-automatic-punctuation] [--enable-speaker-diarization]
        [--enable-word-confidence] [--filter-profanity] [--hints=[HINTS,...]]
        [--max-alternatives=MAX_ALTERNATIVES] [--output-uri=OUTPUT_URI]
        [--region=REGION] [--segments=[SEGMENTS,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ml video detect-explicit-content` | `INPUT_PATH` | POSITIONAL ARGUMENTS | Path to the video to be analyzed. |
| `gcloud ml video detect-explicit-content` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ml video detect-explicit-content` | `--output-uri=OUTPUT_URI` | FLAGS | Location to which the results should be written. |
| `gcloud ml video detect-explicit-content` | `--region=REGION` | FLAGS | Optional Cloud region where annotation should take place. |
| `gcloud ml video detect-explicit-content` | `--segments=[SEGMENTS,...]` | FLAGS | Segments from the video which you want to analyze (by default, the entire video will be treated as one segment). |
| `gcloud ml video detect-labels` | `INPUT_PATH` | POSITIONAL ARGUMENTS | Path to the video to be analyzed. |
| `gcloud ml video detect-labels` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ml video detect-labels` | `--detection-mode=DETECTION_MODE` | FLAGS | The mode of label detection requested. Default: "shot". |
| `gcloud ml video detect-labels` | `--output-uri=OUTPUT_URI` | FLAGS | Location to which the results should be written. |
| `gcloud ml video detect-labels` | `--region=REGION` | FLAGS | Optional Cloud region where annotation should take place. |
| `gcloud ml video detect-labels` | `--segments=[SEGMENTS,...]` | FLAGS | Segments from the video which you want to analyze (by default, the entire video will be treated as one segment). |
| `gcloud ml video detect-shot-changes` | `INPUT_PATH` | POSITIONAL ARGUMENTS | Path to the video to be analyzed. |
| `gcloud ml video detect-shot-changes` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ml video detect-shot-changes` | `--output-uri=OUTPUT_URI` | FLAGS | Location to which the results should be written. |
| `gcloud ml video detect-shot-changes` | `--region=REGION` | FLAGS | Optional Cloud region where annotation should take place. |
| `gcloud ml video detect-shot-changes` | `--segments=[SEGMENTS,...]` | FLAGS | Segments from the video which you want to analyze (by default, the entire video will be treated as one segment). |
| `gcloud ml video operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud ml video operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the operation. |
| `gcloud ml video operations wait` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud ml video operations wait` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the operation. |
| `gcloud beta ml video detect-object` | `INPUT_PATH` | POSITIONAL ARGUMENTS | Path to the video to be analyzed. |
| `gcloud beta ml video detect-object` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml video detect-object` | `--output-uri=OUTPUT_URI` | FLAGS | Location to which the results should be written. |
| `gcloud beta ml video detect-object` | `--region=REGION` | FLAGS | Optional Cloud region where annotation should take place. |
| `gcloud beta ml video detect-object` | `--segments=[SEGMENTS,...]` | FLAGS | Segments from the video which you want to analyze (by default, the entire video will be treated as one segment). |
| `gcloud beta ml video detect-text` | `INPUT_PATH` | POSITIONAL ARGUMENTS | Path to the video to be analyzed. |
| `gcloud beta ml video detect-text` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml video detect-text` | `--language-hints=[LANGUAGE_HINTS,...]` | FLAGS | Language hints can be specified if the languages to be detected are known beforehand. |
| `gcloud beta ml video detect-text` | `--output-uri=OUTPUT_URI` | FLAGS | Location to which the results should be written. |
| `gcloud beta ml video detect-text` | `--region=REGION` | FLAGS | Optional Cloud region where annotation should take place. |
| `gcloud beta ml video detect-text` | `--segments=[SEGMENTS,...]` | FLAGS | Segments from the video which you want to analyze (by default, the entire video will be treated as one segment). |
| `gcloud beta ml video transcribe-speech` | `INPUT_PATH` | POSITIONAL ARGUMENTS | Path to the video to be analyzed. |
| `gcloud beta ml video transcribe-speech` | `--language-code=LANGUAGE_CODE` | REQUIRED FLAGS | The language of the supplied audio as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. |
| `gcloud beta ml video transcribe-speech` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta ml video transcribe-speech` | `--audio-tracks=[AUDIO_TRACKS,...]` | OPTIONAL FLAGS | For file formats, such as MXF or MKV, supporting multiple audio tracks, specify up to two commas separated tracks. |
| `gcloud beta ml video transcribe-speech` | `--diarization-speaker-count=DIARIZATION_SPEAKER_COUNT` | OPTIONAL FLAGS | Optional estimated number of speakers in the conversation. |
| `gcloud beta ml video transcribe-speech` | `--enable-automatic-punctuation` | OPTIONAL FLAGS | If enabled, adds punctuation to recognition result hypotheses. |
| `gcloud beta ml video transcribe-speech` | `--enable-speaker-diarization` | OPTIONAL FLAGS | If enabled, perform speaker detection for each recognized word in the top alternative of the recognition result using a speaker\_tag provided in the WordInfo results section. |
| `gcloud beta ml video transcribe-speech` | `--enable-word-confidence` | OPTIONAL FLAGS | If enabled, the top result includes a list of words and the confidence for those words. |
| `gcloud beta ml video transcribe-speech` | `--filter-profanity` | OPTIONAL FLAGS | If enabled, the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks, e.g. f\*\*\*. |
| `gcloud beta ml video transcribe-speech` | `--hints=[HINTS,...]` | OPTIONAL FLAGS | list of strings containing words and phrases "hints" so that the speech recognition is more likely to recognize them. |
| `gcloud beta ml video transcribe-speech` | `--max-alternatives=MAX_ALTERNATIVES` | OPTIONAL FLAGS | Maximum number of recognition hypotheses to be returned. |
| `gcloud beta ml video transcribe-speech` | `--output-uri=OUTPUT_URI` | OPTIONAL FLAGS | Location to which the results should be written. |
| `gcloud beta ml video transcribe-speech` | `--region=REGION` | OPTIONAL FLAGS | Optional Cloud region where annotation should take place. |
| `gcloud beta ml video transcribe-speech` | `--segments=[SEGMENTS,...]` | OPTIONAL FLAGS | Segments from the video which you want to analyze (by default, the entire video will be treated as one segment). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `detect-explicit-content` / `detect-labels` / `detect-object` / `detect-shot-changes` / `detect-text` / `transcribe-speech` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the example of `gcloud beta ml video transcribe-speech` in `gcloud help` passes only the video (`gs://my_bucket/input_file.mp4`), but the SYNOPSIS requires `--language-code=LANGUAGE_CODE` (REQUIRED FLAGS), and gcloud 593.0.0 rejects the example ("argument --language-code: Must be specified."). This page adds `--language-code=en-US`, the example value given in the `--language-code` description ("Example: "en-US"") (Adapted; use the language of the audio).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ml/video (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
