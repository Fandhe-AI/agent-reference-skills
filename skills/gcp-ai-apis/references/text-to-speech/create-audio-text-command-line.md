---
source: https://docs.cloud.google.com/text-to-speech/docs/create-audio-text-command-line
---

# Create audio from text by using the command line

Quickstart that sends an HTTP POST request to the Cloud Text-to-Speech `v1` `text:synthesize` endpoint with `curl`, then decodes the base64 `audioContent` into an MP3 file.

## Signature / Usage

### Prerequisites

Enable Cloud Text-to-Speech on a project, make sure billing is enabled, and install and initialize the Google Cloud CLI:

```bash
gcloud init
```

### Request

POST to `https://texttospeech.googleapis.com/v1/text:synthesize`. Specify the voice in `voice`, the text in `input.text` and the audio type in `audioConfig`. Replace `PROJECT_ID` with the alphanumeric ID of your Google Cloud project.

Request JSON body (save as `request.json`):

```json
{
  "input": {
    "text": "Android is a mobile operating system developed by Google, based on the Linux kernel and designed primarily for touchscreen mobile devices such as smartphones and tablets."
  },
  "voice": {
    "languageCode": "en-gb",
    "name": "en-GB-Standard-A",
    "ssmlGender": "FEMALE"
  },
  "audioConfig": {
    "audioEncoding": "MP3"
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://texttospeech.googleapis.com/v1/text:synthesize"
```

Response:

```json
{
  "audioContent": "//NExAASCCIIAAhEAGAAEMW4kAYPnwwIKw/BBTpwTvB+IAxIfghUfW.."
}
```

### Decode the audio

Copy the `audioContent` value into `synthesize-output-base64.txt`, then decode it into `synthesized-audio.mp3` (macOS form shown; the Linux form uses `base64 SOURCE_BASE64_TEXT_FILE -d > DESTINATION_AUDIO_FILE`, Windows uses `certutil -decode`).

Adapted (not in the official docs): the official block starts the command with a `$ ` shell prompt, which the shell would run as a command named `$`; the prompt is removed, and the input file is passed with `-i` because the macOS `base64` does not take it as a positional argument.

```bash
base64 --decode -i SOURCE_BASE64_TEXT_FILE > DESTINATION_AUDIO_FILE
```

## Notes

- The REST sample authenticates with `gcloud auth print-access-token` for a user account (`gcloud init` or `gcloud auth login`, or Cloud Shell). The page text also mentions `gcloud auth application-default print-access-token`.
- If you use an external identity provider (IdP), first sign in to the gcloud CLI with your federated identity.
- The source also shows a PowerShell (Windows) request form and Windows / Linux decode variants; they are omitted here.
- Corrected from the official docs: the macOS decode command is written `$ base64 --decode SOURCE_BASE64_TEXT_FILE > DESTINATION_AUDIO_FILE` with a leading shell prompt. The macOS `base64` usage is `base64 [-Ddh] [-b num] [-i in_file] [-o out_file]` ("-i, --input       input file (default: "-" for stdin)"); run with a positional file it exits with `base64: invalid argument` (checked with `/usr/bin/base64` on macOS 27.2.1, 2026-11-29) and leaves the redirect target empty, so the input file is passed with `-i`.
- The source's clean-up step deletes the project in the Google Cloud console to avoid charges; do this only with a disposable project.
- Source: https://docs.cloud.google.com/text-to-speech/docs/create-audio-text-command-line (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [basics.md](./basics.md)
- [chirp3-hd.md](./chirp3-hd.md)
- [gemini-tts.md](./gemini-tts.md)
