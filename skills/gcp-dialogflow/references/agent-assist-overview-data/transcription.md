---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/transcription
---

# Voice transcription

Voice transcription converts streaming audio to transcribed text in real time, because Agent Assist makes suggestions based on text. Audio can be transcribed through the SIPREC feature or by making gRPC calls with audio data as payload; this page describes the gRPC (`StreamingAnalyzeContent`) path. It works using Speech-to-Text streaming speech recognition.

## Signature / Usage

### Send audio data and get a transcript

Create participants (call `create` on the participant and specify the `role`; only an `END_USER` or a `HUMAN_AGENT` participant can call `StreamingAnalyzeContent`, which is required to get a transcription), then stream audio. The first request in the stream must be `InputAudioConfig` (its fields override the corresponding settings at `ConversationProfile.stt_config`); don't send audio until the second request. Half close the stream (or stop sending in some languages like Python) when you see `is_final` set to `true` in `StreamingAnalyzeContentResponse.recognition_result`; the server then sends the response containing the final transcript, with potential Dialogflow or Agent Assist suggestions. Start a new stream after the previous one is closed.

### Streaming recognition request code sample (Python; `main()` of the official sample)

The source sample also defines `ResumableMicrophoneStream` and uses the `conversation_management` and `participant_management` helper modules (from https://github.com/GoogleCloudPlatform/python-docs-samples/tree/main/dialogflow; links pinned to a commit are in Notes); only `main()` is kept here. Authenticate with Application Default Credentials.

```python
def main():
    """start bidirectional streaming from microphone input to Dialogflow API"""
    # Create conversation.
    conversation = conversation_management.create_conversation(
        project_id=PROJECT_ID, conversation_profile_id=CONVERSATION_PROFILE_ID
    )

    conversation_id = conversation.name.split("conversations/")[1].rstrip()

    # Create end user participant.
    end_user = participant_management.create_participant(
        project_id=PROJECT_ID, conversation_id=conversation_id, role="END_USER"
    )
    participant_id = end_user.name.split("participants/")[1].rstrip()

    mic_manager = ResumableMicrophoneStream(SAMPLE_RATE, CHUNK_SIZE)
    print(mic_manager.chunk_size)
    sys.stdout.write(YELLOW)
    sys.stdout.write('\nListening, say "Quit" or "Exit" to stop.\n\n')
    sys.stdout.write("End (ms)       Transcript Results/Status\n")
    sys.stdout.write("=====================================================\n")

    with mic_manager as stream:
        while not stream.closed:
            terminate = False
            while not terminate:
                try:
                    print(f"New Streaming Analyze Request: {stream.restart_counter}")
                    stream.restart_counter += 1
                    # Send request to streaming and get response.
                    responses = participant_management.analyze_content_audio_stream(
                        conversation_id=conversation_id,
                        participant_id=participant_id,
                        sample_rate_herz=SAMPLE_RATE,
                        stream=stream,
                        timeout=RESTART_TIMEOUT,
                        language_code="en-US",
                        single_utterance=False,
                        # Uncomment to process multiple utterances detected in the audio stream
                        # individually instead of stitching together to form a single utterance.
                        # output_multiple_utterances=True,
                    )

                    # Now, print the final transcription responses to user.
                    for response in responses:
                        if response.message:
                            print(response)
                        if response.recognition_result.is_final:
                            print(response)
                            # offset return from recognition_result is relative
                            # to the beginning of audio stream.
                            offset = response.recognition_result.speech_end_offset
                            stream.is_final_offset = int(
                                offset.seconds * 1000 + offset.microseconds / 1000
                            )
                            transcript = response.recognition_result.transcript
                            # Half-close upon final results for better streaming experiences
                            # (in Python just stop yielding requests)
                            if stream.is_final_offset > HALF_CLOSE_DURATION_MS:
                                stream.is_final = True
                            # Exit recognition if any of the transcribed phrase could be
                            # one of our keywords.
                            if re.search(r"\b(exit|quit)\b", transcript, re.I):
                                sys.stdout.write(YELLOW)
                                sys.stdout.write("Exiting...\n")
                                terminate = True
                                stream.closed = True
                                break
                except OutOfRange:
                    print("Maximum audio duration exceeded in the stream, restarting.")
                except DeadlineExceeded:
                    print("Deadline Exceeded, restarting.")

            if terminate:
                conversation_management.complete_conversation(
                    project_id=PROJECT_ID, conversation_id=conversation_id
                )
                break
```

## Notes

- The GitHub link `https://github.com/GoogleCloudPlatform/python-docs-samples/tree/main/dialogflow` is the source's own link to the repository's default branch (`main`), not to a commit or tag, so the files behind it can change after the retrieval date (2026-11-28). Pinned copies of the helper modules: https://github.com/GoogleCloudPlatform/python-docs-samples/blob/3df3ff2ae7c8e1313456afa4e662244f6a275f65/dialogflow/conversation_management.py and https://github.com/GoogleCloudPlatform/python-docs-samples/blob/3df3ff2ae7c8e1313456afa4e662244f6a275f65/dialogflow/participant_management.py. Commit `3df3ff2ae7c8e1313456afa4e662244f6a275f65` (committed 2026-11-26T22:02:10Z) is the latest commit of the default branch on or before the retrieval date; it was determined with the GitHub commits API, not taken from the docs page, which names no commit. Both files (and `dialogflow/streaming_transcription.py`) exist at that commit; the excerpt above was not compared with the files at that commit.
- `InputAudioConfig` (first request): `audioEncoding` needs to be set to `AUDIO_ENCODING_LINEAR_16` or `AUDIO_ENCODING_MULAW`; `model` is the Speech-to-Text model used to transcribe your audio, set to `chirp_3` (the variant doesn't impact transcription quality, so you can leave **Speech model variant** unspecified or choose **Use best available**); `singleUtterance` should be set to `false` for best transcription quality (you should not expect `END_OF_SINGLE_UTTERANCE` if `singleUtterance` is `false`, but you can depend on `isFinal==true` inside `StreamingAnalyzeContentResponse.recognition_result` to half-close the stream).
- Optional additional parameters (contact your Google representative to gain access): `languageCode` (`language_code` of the audio; the default value is `en-US`); `alternativeLanguageCodes` (only at GA level readiness for the Chirp 3 model; additional languages that might be detected in the audio; Agent Assist uses the `language_code` field to automatically detect the language at the beginning of the audio and defaults to it in all following conversation turns); `phraseSets` (the Speech-to-Text model adaptation `phraseSet` resource name; for Chirp 3, add inline phrases separated by newlines, with no commas; with other models like `telephony`, first create the `phraseSet` using the Speech-to-Text API and specify the resource name here).
- The final transcription is in `StreamingAnalyzeContentResponse.message.content`, and also in Pub/Sub if you enable Pub/Sub notifications.
- Voice transcription is supported at the GA level only when used with the telephony or Chirp 3 model. For optimal transcription quality, Chirp 3 is recommended, subject to regional availability. Agent Assist does not restrict which Speech-to-Text models (standard and enhanced) you can use.
- Prerequisites: create a Google Cloud project, enable the Dialogflow API, and contact your Google representative to make sure your account has access to Speech-to-Text enhanced models.
- Create a conversation profile with the Agent Assist console or the `create` method on `ConversationProfile`; configure `ConversationProfile.stt_config` as the default `InputAudioConfig`. To enable long form models (for example telephony model, Chirp 3 model) for telephony integration, select **Use Long Form Model for AA Telephony SipRec Integration** on the conversation profile.
- Audio re-send: audio data generated after the last `speech_end_offset` of the response with `is_final=true`, up to the new stream start time, needs to be re-sent to `StreamingAnalyzeContent` for best transcription quality.
- Best practice: message send time is when an utterance begins; use it to determine the order in which your contact center displays or analyzes voice messages.
- Check the Agent Assist languages page for language availability of transcription. You can also use the extended streaming feature or the `BidiStreamingAnalyzeContent` API for the integration.
- Transcribed streaming audio can also be used with Customer Experience Insights (for example Topic Modeling); Customer Experience Insights is covered by `gcp-gemini-enterprise-cx`. Speech-to-Text itself is covered by `gcp-ai-apis`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/transcription (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [transcription-with-chirp3.md](./transcription-with-chirp3.md)
- [bidi-stream-api.md](./bidi-stream-api.md)
- [extended-streaming.md](./extended-streaming.md)
- [pub-sub.md](./pub-sub.md)
- [languages.md](./languages.md)
