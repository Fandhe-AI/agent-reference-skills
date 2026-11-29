---
source: https://docs.cloud.google.com/dialogflow/es/docs/how/detect-intent-audio
---

# Dialogflow ES Detect Intent with Audio Input

Send audio input in a `detectIntent` request (method on the `Sessions` type); Dialogflow converts the audio to text before it attempts an intent match. This applies only when you use the API for end-user interactions; if you use an integration, skip it.

## Signature / Usage

### Encode the sample audio (Linux)

The sample `book-a-room.wav` says "book a room". The audio must be Base64-encoded for the JSON request.

```bash
wget https://cloud.google.com/dialogflow/es/docs/data/book-a-room.wav
base64 -w 0 book-a-room.wav > book-a-room.b64
```

### REST request

Replace `PROJECT_ID` (your Google Cloud project ID) and `AUDIO` (the Base64-encoded audio content).

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/agent/sessions/123456789:detectIntent
```

Request JSON body, saved as `request.json`:

```json
{
  "queryInput": {
    "audioConfig": {
      "languageCode": "en-US"
    }
  },
  "inputAudio": "AUDIO"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/agent/sessions/123456789:detectIntent"
```

Response similar to:

```json
{
  "responseId": "3c1e5a89-75b9-4c3f-b63d-4b1351dd5e32",
  "queryResult": {
    "queryText": "book a room",
    "action": "room.reservation",
    "parameters": {
      "time": "",
      "date": "",
      "guests": "",
      "duration": "",
      "location": ""
    },
    "fulfillmentText": "I can help with that. Where would you like to reserve a room?",
    "fulfillmentMessages": [
      {
        "text": {
          "text": [
            "I can help with that. Where would you like to reserve a room?"
          ]
        }
      }
    ],
    "intent": {
      "name": "projects/PROJECT_ID/agent/intents/e8f6a63e-73da-4a1a-8bfc-857183f71228",
      "displayName": "room.reservation"
    },
    "intentDetectionConfidence": 1,
    "diagnosticInfo": {},
    "languageCode": "en-us"
  }
}
```

### Go client library

The source's Go sample is the function only; the package clause and imports (`context`, `fmt`, `os`, and the Dialogflow `dialogflow` / `dialogflowpb` packages) are not shown in the source.

```go
func DetectIntentAudio(projectID, sessionID, audioFile, languageCode string) (string, error) {
	ctx := context.Background()

	sessionClient, err := dialogflow.NewSessionsClient(ctx)
	if err != nil {
		return "", err
	}
	defer sessionClient.Close()

	if projectID == "" || sessionID == "" {
		return "", fmt.Errorf("detect.DetectIntentAudio empty project (%s) or session (%s)", projectID, sessionID)
	}

	sessionPath := fmt.Sprintf("projects/%s/agent/sessions/%s", projectID, sessionID)

	// In this example, we hard code the encoding and sample rate for simplicity.
	audioConfig := dialogflowpb.InputAudioConfig{AudioEncoding: dialogflowpb.AudioEncoding_AUDIO_ENCODING_LINEAR_16, SampleRateHertz: 16000, LanguageCode: languageCode}

	queryAudioInput := dialogflowpb.QueryInput_AudioConfig{AudioConfig: &audioConfig}

	audioBytes, err := os.ReadFile(audioFile)
	if err != nil {
		return "", err
	}

	queryInput := dialogflowpb.QueryInput{Input: &queryAudioInput}
	request := dialogflowpb.DetectIntentRequest{Session: sessionPath, QueryInput: &queryInput, InputAudio: audioBytes}

	response, err := sessionClient.DetectIntent(ctx, &request)
	if err != nil {
		return "", err
	}

	queryResult := response.GetQueryResult()
	fulfillmentText := queryResult.GetFulfillmentText()
	return fulfillmentText, nil
}
```

## Notes

- Fields in the samples: `queryInput.audioConfig.languageCode` is `en-US` in the REST sample; `inputAudio` carries the Base64-encoded audio content (`AUDIO`). The Go sample hard codes `AudioEncoding_AUDIO_ENCODING_LINEAR_16` and `SampleRateHertz: 16000` "for simplicity".
- Before this guide: read Dialogflow basics (https://docs.cloud.google.com/dialogflow/es/docs/basics) and complete the setup steps (https://docs.cloud.google.com/dialogflow/es/docs/quick/setup). Create an agent in the Dialogflow ES console (https://dialogflow.cloud.google.com).
- The sample uses session ID `123456789`; the sample response's `queryResult.action` is `room.reservation` and the fulfillment text asks the user for more information.
- Base64 encoding of audio content: https://docs.cloud.google.com/speech-to-text/docs/base64-encoding.
- The REST sample request body sends only `languageCode` in `audioConfig`; the client library samples also set the encoding and sample rate. The source does not say whether they are optional for REST.
- Omitted: the source also shows PowerShell and APIs Explorer forms, Java, Node.js and Python samples (their code blocks contain documentation URLs in place of identifiers and were left out), and C#, PHP and Ruby pointers.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/how/detect-intent-audio (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- This page covers Dialogflow ES (`v2`). Dialogflow CX is covered by the CX categories of this skill.

## Related

- [api-overview.md](./api-overview.md)
- [region.md](./region.md)
