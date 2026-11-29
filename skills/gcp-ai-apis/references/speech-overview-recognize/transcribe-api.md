---
source: https://docs.cloud.google.com/speech-to-text/docs/quickstarts/transcribe-api
---

# Quickstart: Transcribe Audio with the REST API

Send a speech recognition request to Speech-to-Text using the REST interface and `curl`, with a Speech-to-Text v2 `recognize` request (`v2/projects/PROJECT_ID/locations/global/recognizers/_:recognize`).

## Signature / Usage

### Create the request file

Replace `/full/path/to/audio/file.wav` with the path to the audio file you want to transcribe:

```bash
echo "{
  \"config\": {
    \"auto_decoding_config\": {},
    \"language_codes\": [\"en-US\"],
    \"model\": \"long\"
  },
  \"content\": \"$(base64 -w 0 /full/path/to/audio/file.wav | sed 's/+/-/g; s/\//_/g')\"
}" > /tmp/data.txt
```

### Send the recognize request

```bash
curl -X POST -H "Content-Type: application/json; charset=utf-8" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -d @/tmp/data.txt \
    https://speech.googleapis.com/v2/projects/PROJECT_ID/locations/global/recognizers/_:recognize
```

You should see a response similar to the following:

```json
{
  "results": [
    {
      "alternatives": [
        {
          "transcript": "how old is the Brooklyn Bridge",
          "confidence": 0.98267895
        }
      ]
    }
  ]
}
```

## Notes

- To pass a filename to `curl`, use the `-d` option and precede the filename with an `@` sign.
- The source does not state which operating systems support `base64 -w 0`.
- The request file sets `auto_decoding_config` to `{}`, `language_codes` to `["en-US"]` and `model` to `long`; `content` is the Base64 output of the audio file piped through `sed 's/+/-/g; s/\//_/g'`.
- The response JSON is shown without the indentation of the source's numbered list.
- Clean-up in the source: optionally run `gcloud auth application-default revoke` and `gcloud auth revoke`; deleting the whole project is also described there and deletes everything in it, so use a disposable project.
- For the service overview see https://docs.cloud.google.com/speech-to-text/docs/basics. Client libraries: https://docs.cloud.google.com/speech-to-text/docs/client-libraries. Client library patterns belong to `gcp-client-libraries`.
- Source: https://docs.cloud.google.com/speech-to-text/docs/quickstarts/transcribe-api (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [sync-recognize.md](./sync-recognize.md)
- [recognizers.md](./recognizers.md)
- [best-practices.md](./best-practices.md)
