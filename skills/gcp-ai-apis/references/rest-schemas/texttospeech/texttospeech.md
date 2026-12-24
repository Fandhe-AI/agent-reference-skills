---
source:
  - https://texttospeech.googleapis.com/$discovery/rest?version=v1
  - https://texttospeech.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Text-to-Speech API message schemas (texttospeech)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/texttospeech/`.

### `AdvancedVoiceOptions`

- Used for advanced voice options.
- Version: v1 (same fields in v1beta1)

### `AudioConfig`

- Description of audio data to be synthesized.
- Version: v1

### `AudioConfig` (v1beta1)

- Description of audio data to be synthesized.
- Version: v1beta1

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CustomPronunciationParams`

- Pronunciation customization for a phrase.
- Version: v1 (same fields in v1beta1)

### `CustomPronunciations`

- A collection of pronunciation customizations.
- Version: v1 (same fields in v1beta1)

### `CustomVoiceParams`

- Description of the custom voice to be synthesized.
- Version: v1 (same fields in v1beta1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudTexttospeechV1SynthesizeLongAudioMetadata`

- Metadata for response returned by the `SynthesizeLongAudio` method.
- Version: v1

### `GoogleCloudTexttospeechV1beta1SynthesizeLongAudioMetadata`

- Metadata for response returned by the `SynthesizeLongAudio` method.
- Version: v1beta1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta1)

### `ListVoicesResponse`

- The message returned to the client by the `ListVoices` method.
- Version: v1 (same fields in v1beta1)

### `MultiSpeakerMarkup`

- A collection of turns for multi-speaker synthesis.
- Version: v1 (same fields in v1beta1)

### `MultiSpeakerVoiceConfig`

- Configuration for a multi-speaker text-to-speech setup. Enables the use of up to two distinct voices in a single synthesis request.
- Version: v1 (same fields in v1beta1)

### `MultispeakerPrebuiltVoice`

- Configuration for a single speaker in a Gemini TTS multi-speaker setup. Enables dialogue between two speakers.
- Version: v1 (same fields in v1beta1)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta1)

### `SafetySetting`

- Safety setting for a single harm category.
- Version: v1 (same fields in v1beta1)

### `SafetySettings`

- Safety settings for the request.
- Version: v1 (same fields in v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1)

### `SynthesisInput`

- Contains text input to be synthesized. Either `text` or `ssml` must be supplied. Supplying both or neither returns google.rpc.Code.INVALID_ARGUMENT. The input size is limited to 5000 bytes.
- Version: v1 (same fields in v1beta1)

### `SynthesizeLongAudioMetadata`

- Metadata for response returned by the `SynthesizeLongAudio` method.
- Version: v1 (same fields in v1beta1)

### `SynthesizeLongAudioRequest`

- The top-level message sent by the client for the `SynthesizeLongAudio` method.
- Version: v1 (same fields in v1beta1)

### `SynthesizeSpeechRequest`

- The top-level message sent by the client for the `SynthesizeSpeech` method.
- Version: v1

### `SynthesizeSpeechRequest` (v1beta1)

- The top-level message sent by the client for the `SynthesizeSpeech` method.
- Version: v1beta1

### `SynthesizeSpeechResponse`

- The message returned to the client by the `SynthesizeSpeech` method.
- Version: v1

### `SynthesizeSpeechResponse` (v1beta1)

- The message returned to the client by the `SynthesizeSpeech` method.
- Version: v1beta1

### `Timepoint`

- This contains a mapping between a certain point in the input text and a corresponding time in the output audio.
- Version: v1beta1

### `Turn`

- A multi-speaker turn.
- Version: v1 (same fields in v1beta1)

### `Voice`

- Description of a voice supported by the TTS service.
- Version: v1 (same fields in v1beta1)

### `VoiceCloneParams`

- The configuration of Voice Clone feature.
- Version: v1 (same fields in v1beta1)

### `VoiceSelectionParams`

- Description of which voice to use for a synthesis request.
- Version: v1 (same fields in v1beta1)

### Shape of `AdvancedVoiceOptions`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "enableTextnorm": "boolean",
  "lowLatencyJourneySynthesis": "boolean",
  "relaxSafetyFilters": "boolean",
  "safetySettings": "SafetySettings"
}
```

### Example `AdvancedVoiceOptions` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`relaxSafetyFilters`; see the table and Notes).

```json
{
  "enableTextnorm": false,
  "lowLatencyJourneySynthesis": false,
  "safetySettings": {}
}
```

## Options / Props

### `AdvancedVoiceOptions` fields

| Field | Type | Description |
|---|---|---|
| `enableTextnorm` | boolean | Optional. If true, textnorm will be applied to text input. This feature is enabled by default. Only applies for Gemini TTS. |
| `lowLatencyJourneySynthesis` | boolean | Only for Journey voices. If false, the synthesis is context aware and has a higher latency. |
| `relaxSafetyFilters` | boolean | Optional. Input only. Deprecated, use safety_settings instead. If true, relaxes safety filters for Gemini TTS. REST JSON field name of the replacement (a separate field with its own type; see its row): `safetySettings` (`safety_settings` in the description). |
| `safetySettings` | SafetySettings | Optional. Input only. This applies to Gemini TTS only. If set, the category specified in the safety setting will be blocked if the harm probability is above the threshold. Otherwise, the safety filter will be disabled by default. |

### `AudioConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioEncoding` | string enum | Required. The format of the audio byte stream. Values: `AUDIO_ENCODING_UNSPECIFIED`, `LINEAR16`, `MP3`, `OGG_OPUS`, `MULAW`, `ALAW`, `PCM`, `M4A`. |
| `effectsProfileId` | `array<string>` | Optional. Input only. An identifier which selects 'audio effects' profiles that are applied on (post synthesized) text to speech. Effects are applied on top of each other in the order they are given. See audio profiles (https://cloud.google.com/text-to-speech/docs/audio-profiles) for current supported profile ids. |
| `pitch` | number (double) | Optional. Input only. Speaking pitch, in the range \[-20.0, 20.0\]. 20 means increase 20 semitones from the original pitch. -20 means decrease 20 semitones from the original pitch. |
| `sampleRateHertz` | integer (int32) | Optional. The synthesis sample rate (in hertz) for this audio. When this is specified in SynthesizeSpeechRequest, if this is different from the voice's natural sample rate, then the synthesizer will honor this request by converting to the desired sample rate (which might result in worse audio quality), unless the specified sample rate is not supported for the encoding chosen, in which case it will fail the request and return google.rpc.Code.INVALID_ARGUMENT. |
| `speakingRate` | number (double) | Optional. Input only. Speaking rate/speed, in the range \[0.25, 2.0\]. 1.0 is the normal native speed supported by the specific voice. 2.0 is twice as fast, and 0.5 is half as fast. If unset(0.0), defaults to the native 1.0 speed. Any other values < 0.25 or > 2.0 will return an error. |
| `volumeGainDb` | number (double) | Optional. Input only. Volume gain (in dB) of the normal native volume supported by the specific voice, in the range \[-96.0, 16.0\]. If unset, or set to a value of 0.0 (dB), will play at normal native signal amplitude. A value of -6.0 (dB) will play at approximately half the amplitude of the normal native signal amplitude. A value of +6.0 (dB) will play at approximately twice the amplitude of the normal native signal amplitude. Strongly recommend not to exceed +10 (dB) as there's usually no effective increase in loudness for any value greater than that. |

### `AudioConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `audioEncoding` | string enum | Required. The format of the audio byte stream. Values: `AUDIO_ENCODING_UNSPECIFIED`, `LINEAR16`, `MP3`, `MP3_64_KBPS`, `OGG_OPUS`, `MULAW`, `ALAW`, `PCM`, `M4A`. |
| `effectsProfileId` | `array<string>` | Optional. Input only. An identifier which selects 'audio effects' profiles that are applied on (post synthesized) text to speech. Effects are applied on top of each other in the order they are given. See audio profiles (https://cloud.google.com/text-to-speech/docs/audio-profiles) for current supported profile ids. |
| `pitch` | number (double) | Optional. Input only. Speaking pitch, in the range \[-20.0, 20.0\]. 20 means increase 20 semitones from the original pitch. -20 means decrease 20 semitones from the original pitch. |
| `sampleRateHertz` | integer (int32) | Optional. The synthesis sample rate (in hertz) for this audio. When this is specified in SynthesizeSpeechRequest, if this is different from the voice's natural sample rate, then the synthesizer will honor this request by converting to the desired sample rate (which might result in worse audio quality), unless the specified sample rate is not supported for the encoding chosen, in which case it will fail the request and return google.rpc.Code.INVALID_ARGUMENT. |
| `speakingRate` | number (double) | Optional. Input only. Speaking rate/speed, in the range \[0.25, 2.0\]. 1.0 is the normal native speed supported by the specific voice. 2.0 is twice as fast, and 0.5 is half as fast. If unset(0.0), defaults to the native 1.0 speed. Any other values < 0.25 or > 2.0 will return an error. |
| `volumeGainDb` | number (double) | Optional. Input only. Volume gain (in dB) of the normal native volume supported by the specific voice, in the range \[-96.0, 16.0\]. If unset, or set to a value of 0.0 (dB), will play at normal native signal amplitude. A value of -6.0 (dB) will play at approximately half the amplitude of the normal native signal amplitude. A value of +6.0 (dB) will play at approximately twice the amplitude of the normal native signal amplitude. Strongly recommend not to exceed +10 (dB) as there's usually no effective increase in loudness for any value greater than that. |

### `CustomPronunciationParams` fields

| Field | Type | Description |
|---|---|---|
| `phoneticEncoding` | string enum | The phonetic encoding of the phrase. Values: `PHONETIC_ENCODING_UNSPECIFIED`, `PHONETIC_ENCODING_IPA`, `PHONETIC_ENCODING_X_SAMPA`, `PHONETIC_ENCODING_JAPANESE_YOMIGANA`, `PHONETIC_ENCODING_PINYIN`. |
| `phrase` | string | The phrase to which the customization is applied. The phrase can be multiple words, such as proper nouns, but shouldn't span the length of the sentence. |
| `pronunciation` | string | The pronunciation of the phrase. This must be in the phonetic encoding specified above. |

### `CustomPronunciations` fields

| Field | Type | Description |
|---|---|---|
| `pronunciations` | `array<CustomPronunciationParams>` | The pronunciation customizations are applied. |

### `CustomVoiceParams` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Required. The name of the AutoML model that synthesizes the custom voice. |
| `reportedUsage` | string enum | Optional. Deprecated. The usage of the synthesized audio to be reported. Values: `REPORTED_USAGE_UNSPECIFIED`, `REALTIME`, `OFFLINE`. |

### `GoogleCloudTexttospeechV1SynthesizeLongAudioMetadata` fields

| Field | Type | Description |
|---|---|---|
| `lastUpdateTime` | string (google-datetime) | Deprecated. Do not use. |
| `progressPercentage` | number (double) | The progress of the most recent processing update in percentage, ie. 70.0%. |
| `startTime` | string (google-datetime) | Time when the request was received. |

### `GoogleCloudTexttospeechV1beta1SynthesizeLongAudioMetadata` fields

| Field | Type | Description |
|---|---|---|
| `lastUpdateTime` | string (google-datetime) | Deprecated. Do not use. |
| `progressPercentage` | number (double) | The progress of the most recent processing update in percentage, ie. 70.0%. |
| `startTime` | string (google-datetime) | Time when the request was received. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListVoicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `voices` | `array<Voice>` | The list of voices. |

### `MultiSpeakerMarkup` fields

| Field | Type | Description |
|---|---|---|
| `turns` | `array<Turn>` | Required. Speaker turns. |

### `MultiSpeakerVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `speakerVoiceConfigs` | `array<MultispeakerPrebuiltVoice>` | Required. A list of configurations for the voices of the speakers. Exactly two speaker voice configurations must be provided. |

### `MultispeakerPrebuiltVoice` fields

| Field | Type | Description |
|---|---|---|
| `speakerAlias` | string | Required. The speaker alias of the voice. This is the user-chosen speaker name that is used in the multispeaker text input, such as "Speaker1". |
| `speakerId` | string | Required. The speaker ID of the voice. See https://cloud.google.com/text-to-speech/docs/gemini-tts#voice_options for available values. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `SafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | The harm category to apply the safety setting to. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`. |
| `threshold` | string enum | The harm block threshold for the safety setting. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `SafetySettings` fields

| Field | Type | Description |
|---|---|---|
| `settings` | `array<SafetySetting>` | The safety settings for the request. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `SynthesisInput` fields

| Field | Type | Description |
|---|---|---|
| `customPronunciations` | CustomPronunciations | Optional. The pronunciation customizations are applied to the input. If this is set, the input is synthesized using the given pronunciation customizations. The initial support is for en-us, with plans to expand to other locales in the future. Instant Clone voices aren't supported. In order to customize the pronunciation of a phrase, there must be an exact match of the phrase in the input types. If using SSML, the phrase must not be inside a phoneme tag. |
| `markup` | string | Markup for Chirp 3: HD voices specifically. This field may not be used with any other voices. |
| `multiSpeakerMarkup` | MultiSpeakerMarkup | The multi-speaker input to be synthesized. Only applicable for multi-speaker synthesis. |
| `prompt` | string | This system instruction is supported only for controllable/promptable voice models. If this system instruction is used, we pass the unedited text to Gemini-TTS. Otherwise, a default system instruction is used. AI Studio calls this system instruction, Style Instructions. |
| `ssml` | string | The SSML document to be synthesized. The SSML document must be valid and well-formed. Otherwise the RPC will fail and return google.rpc.Code.INVALID_ARGUMENT. For more information, see SSML (https://cloud.google.com/text-to-speech/docs/ssml). |
| `text` | string | The raw text to be synthesized. |

### `SynthesizeLongAudioMetadata` fields

| Field | Type | Description |
|---|---|---|
| `lastUpdateTime` | string (google-datetime) | Deprecated. Do not use. |
| `progressPercentage` | number (double) | The progress of the most recent processing update in percentage, ie. 70.0%. |
| `startTime` | string (google-datetime) | Time when the request was received. |

### `SynthesizeLongAudioRequest` fields

| Field | Type | Description |
|---|---|---|
| `audioConfig` | AudioConfig (definitions by version: [`AudioConfig` (v1)](#audioconfig), [`AudioConfig` (v1beta1)](#audioconfig-v1beta1)) | Required. The configuration of the synthesized audio. |
| `input` | SynthesisInput | Required. The Synthesizer requires either plain text or SSML as input. |
| `outputGcsUri` | string | Required. Specifies a Cloud Storage URI for the synthesis results. Must be specified in the format: `gs://bucket_name/object_name`, and the bucket must already exist. |
| `voice` | VoiceSelectionParams | Required. The desired voice of the synthesized audio. |

### `SynthesizeSpeechRequest` fields

| Field | Type | Description |
|---|---|---|
| `advancedVoiceOptions` | AdvancedVoiceOptions | Optional. Advanced voice options. |
| `audioConfig` | AudioConfig (definition for this version: [`AudioConfig` (v1)](#audioconfig)) | Required. The configuration of the synthesized audio. |
| `input` | SynthesisInput | Required. The Synthesizer requires either plain text or SSML as input. |
| `voice` | VoiceSelectionParams | Required. The desired voice of the synthesized audio. |

### `SynthesizeSpeechRequest` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `advancedVoiceOptions` | AdvancedVoiceOptions | Optional. Advanced voice options. |
| `audioConfig` | AudioConfig (definition for this version: [`AudioConfig` (v1beta1)](#audioconfig-v1beta1)) | Required. The configuration of the synthesized audio. |
| `enableTimePointing` | `array<string enum>` | Whether and what timepoints are returned in the response. Values: `TIMEPOINT_TYPE_UNSPECIFIED`, `SSML_MARK`. |
| `input` | SynthesisInput | Required. The Synthesizer requires either plain text or SSML as input. |
| `voice` | VoiceSelectionParams | Required. The desired voice of the synthesized audio. |

### `SynthesizeSpeechResponse` fields

| Field | Type | Description |
|---|---|---|
| `audioContent` | string (byte) | The audio data bytes encoded as specified in the request, including the header for encodings that are wrapped in containers (e.g. MP3, OGG_OPUS). For LINEAR16 audio, we include the WAV header. Note: as with all bytes fields, protobuffers use a pure binary representation, whereas JSON representations use base64. |

### `SynthesizeSpeechResponse` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `audioConfig` | AudioConfig (definition for this version: [`AudioConfig` (v1beta1)](#audioconfig-v1beta1)) | The audio metadata of `audio_content`. |
| `audioContent` | string (byte) | The audio data bytes encoded as specified in the request, including the header for encodings that are wrapped in containers (e.g. MP3, OGG_OPUS). For LINEAR16 audio, we include the WAV header. Note: as with all bytes fields, protobuffers use a pure binary representation, whereas JSON representations use base64. |
| `timepoints` | `array<Timepoint>` | A link between a position in the original request input and a corresponding time in the output audio. It's only supported via `<mark>` of SSML input. |

### `Timepoint` fields

| Field | Type | Description |
|---|---|---|
| `markName` | string | Timepoint name as received from the client within `<mark>` tag. |
| `timeSeconds` | number (double) | Time offset in seconds from the start of the synthesized audio. |

### `Turn` fields

| Field | Type | Description |
|---|---|---|
| `speaker` | string | Required. The speaker of the turn, for example, 'O' or 'Q'. Please refer to documentation for available speakers. |
| `text` | string | Required. The text to speak. |

### `Voice` fields

| Field | Type | Description |
|---|---|---|
| `languageCodes` | `array<string>` | The languages that this voice supports, expressed as BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tags (e.g. "en-US", "es-419", "cmn-tw"). |
| `name` | string | The name of this voice. Each distinct voice has a unique name. |
| `naturalSampleRateHertz` | integer (int32) | The natural sample rate (in hertz) for this voice. |
| `ssmlGender` | string enum | The gender of this voice. Values: `SSML_VOICE_GENDER_UNSPECIFIED`, `MALE`, `FEMALE`, `NEUTRAL`. |

### `VoiceCloneParams` fields

| Field | Type | Description |
|---|---|---|
| `voiceCloningKey` | string | Required. Created by GenerateVoiceCloningKey. |

### `VoiceSelectionParams` fields

| Field | Type | Description |
|---|---|---|
| `customVoice` | CustomVoiceParams | The configuration for a custom voice. If \[CustomVoiceParams.model\] is set, the service will choose the custom voice matching the specified configuration. |
| `languageCode` | string | Required. The language (and potentially also the region) of the voice expressed as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag, e.g. "en-US". This should not include a script tag (e.g. use "cmn-cn" rather than "cmn-Hant-cn"), because the script will be inferred from the input provided in the SynthesisInput. The TTS service will use this parameter to help choose an appropriate voice. Note that the TTS service may choose a voice with a slightly different language code than the one selected; it may substitute a different region (e.g. using en-US rather than en-CA if there isn't a Canadian voice available), or even a different language, e.g. using "nb" (Norwegian Bokmal) instead of "no" (Norwegian)". |
| `modelName` | string | Optional. The name of the model. If set, the service will choose the model matching the specified configuration. |
| `multiSpeakerVoiceConfig` | MultiSpeakerVoiceConfig | Optional. The configuration for a Gemini multi-speaker text-to-speech setup. Enables the use of two distinct voices in a single synthesis request. |
| `name` | string | The name of the voice. If both the name and the gender are not set, the service will choose a voice based on the other parameters such as language_code. |
| `ssmlGender` | string enum | The preferred gender of the voice. If not set, the service will choose a voice based on the other parameters such as language_code and name. Note that this is only a preference, not requirement; if a voice of the appropriate gender is not available, the synthesizer should substitute a voice with a different gender rather than failing the request. Values: `SSML_VOICE_GENDER_UNSPECIFIED`, `MALE`, `FEMALE`, `NEUTRAL`. |
| `voiceClone` | VoiceCloneParams | Optional. The configuration for a voice clone. If \[VoiceCloneParams.voice_clone_key\] is set, the service chooses the voice clone matching the specified configuration. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `texttospeech` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/texttospeech.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260320) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/texttospeech.v1.json, v1beta1 (revision 20260320) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/texttospeech.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the source proto: Discovery dropped the `<mark>` tag name from the v1beta1 `SynthesizeSpeechResponse.timepoints` and `Timepoint.markName` descriptions (shown as an empty code span); in google/cloud/texttospeech/v1beta1/cloud_tts.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/texttospeech/v1beta1/cloud_tts.proto) they read "It's only supported via `<mark>` of SSML input." and "Timepoint name as received from the client within `<mark>` tag.".
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `AdvancedVoiceOptions.relaxSafetyFilters` (v1, v1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated, use safety_settings instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `safetySettings` (`safety_settings` in the description).
- Deprecated: `CustomVoiceParams.reportedUsage` (v1, v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudTexttospeechV1SynthesizeLongAudioMetadata.lastUpdateTime` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Do not use."
- Deprecated: `GoogleCloudTexttospeechV1beta1SynthesizeLongAudioMetadata.lastUpdateTime` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Do not use."
- Deprecated: `SynthesizeLongAudioMetadata.lastUpdateTime` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Do not use."
- Source: https://texttospeech.googleapis.com/$discovery/rest?version=v1, https://texttospeech.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
