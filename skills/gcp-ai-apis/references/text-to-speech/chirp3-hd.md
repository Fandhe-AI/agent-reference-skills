---
source: https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd
---

# Chirp 3: HD voices

Cloud TTS Chirp 3: HD voices are the latest generation of Text-to-Speech technology, powered by the latest generation of generative models. The source shows streaming (`streaming_synthesize`) and online (`synthesize_speech`) requests with the Python client library. SSML support and the voice controls (pace, pause, custom pronunciations) are Preview; see [chirp3-hd-voice-controls.md](./chirp3-hd-voice-controls.md).

## Signature / Usage

### Perform streaming speech synthesis request

The first request must contain the config; each subsequent request must contain text. See `https://docs.cloud.google.com/text-to-speech/docs/libraries` for installing the client library; authenticate with Application Default Credentials.

```python
"""Synthesizes speech from a stream of input text."""
from google.cloud import texttospeech

client = texttospeech.TextToSpeechClient()

# See https://cloud.google.com/text-to-speech/docs/voices for all voices.
streaming_config = texttospeech.StreamingSynthesizeConfig(
    voice=texttospeech.VoiceSelectionParams(
        name="en-US-Chirp3-HD-Charon",
        language_code="en-US",
    )
)

# Set the config for your stream. The first request must contain your config, and then each subsequent request must contain text.
config_request = texttospeech.StreamingSynthesizeRequest(
    streaming_config=streaming_config
)

text_iterator = [
    "Hello there. ",
    "How are you ",
    "today? It's ",
    "such nice weather outside.",
]

# Request generator. Consider using Gemini or another LLM with output streaming as a generator.
def request_generator():
    yield config_request
    for text in text_iterator:
        yield texttospeech.StreamingSynthesizeRequest(
            input=texttospeech.StreamingSynthesisInput(text=text)
        )

streaming_responses = client.streaming_synthesize(request_generator())

for response in streaming_responses:
    print(f"Audio content size in bytes is: {len(response.audio_content)}")
```

### Perform online speech synthesis request

```python
def synthesize_text():
    """Synthesizes speech from the input string of text."""
    from google.cloud import texttospeech

    text = "Hello there."
    client = texttospeech.TextToSpeechClient()

    input_text = texttospeech.SynthesisInput(text=text)

    # Note: the voice can also be specified by name.
    # Names of voices can be retrieved with client.list_voices().
    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name="en-US-Chirp3-HD-Charon",
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    response = client.synthesize_speech(
        input=input_text,
        voice=voice,
        audio_config=audio_config,
    )

    # The response's audio_content is binary.
    with open("output.mp3", "wb") as out:
        out.write(response.audio_content)
        print('Audio content written to file "output.mp3"')

```

## Options / Props

### Voice names

| Gender | Voices |
|--------|--------|
| Female | Achernar, Aoede, Autonoe, Callirrhoe, Despina, Erinome, Gacrux, Kore, Laomedeia, Leda, Pulcherrima, Sulafat, Vindemiatrix, Zephyr |
| Male | Achird, Algenib, Algieba, Alnilam, Charon, Enceladus, Fenrir, Iapetus, Orus, Puck, Rasalgethi, Sadachbia, Sadaltager, Schedar, Umbriel, Zubenelgenubi |

### Language availability

| Language | BCP-47 Code |
|----------|-------------|
| Arabic (Generic) | ar-XA |
| Bengali (India) | bn-IN |
| Bulgarian (Bulgaria) | bg-BG |
| Chinese (Hong Kong) | yue-HK |
| Croatian (Croatia) | hr-HR |
| Czech (Czech Republic) | cs-CZ |
| Danish (Denmark) | da-DK |
| Dutch (Belgium) | nl-BE |
| Dutch (Netherlands) | nl-NL |
| English (Australia) | en-AU |
| English (India) | en-IN |
| English (United Kingdom) | en-GB |
| English (United States) | en-US |
| Estonian (Estonia) | et-EE |
| Finnish (Finland) | fi-FI |
| French (Canada) | fr-CA |
| French (France) | fr-FR |
| German (Germany) | de-DE |
| Greek (Greece) | el-GR |
| Gujarati (India) | gu-IN |
| Hebrew (Israel) | he-IL |
| Hindi (India) | hi-IN |
| Hungarian (Hungary) | hu-HU |
| Indonesian (Indonesia) | id-ID |
| Italian (Italy) | it-IT |
| Japanese (Japan) | ja-JP |
| Kannada (India) | kn-IN |
| Korean (South Korea) | ko-KR |
| Latvian (Latvia) | lv-LV |
| Lithuanian (Lithuania) | lt-LT |
| Malayalam (India) | ml-IN |
| Mandarin Chinese (China) | cmn-CN |
| Marathi (India) | mr-IN |
| Norwegian Bokmål (Norway) | nb-NO |
| Polish (Poland) | pl-PL |
| Portuguese (Brazil) | pt-BR |
| Punjabi (India) | pa-IN |
| Romanian (Romania) | ro-RO |
| Russian (Russia) | ru-RU |
| Serbian (Cyrillic) | sr-RS |
| Slovak (Slovakia) | sk-SK |
| Slovenian (Slovenia) | sl-SI |
| Spanish (Spain) | es-ES |
| Spanish (United States) | es-US |
| Swahili (Kenya) | sw-KE |
| Swedish (Sweden) | sv-SE |
| Tamil (India) | ta-IN |
| Telugu (India) | te-IN |
| Thai (Thailand) | th-TH |
| Turkish (Turkey) | tr-TR |
| Ukrainian (Ukraine) | uk-UA |
| Urdu (India) | ur-IN |
| Vietnamese (Vietnam) | vi-VN |

### Regional availability

Chirp 3: HD voices are available across global, multi-regional and regional Cloud Text-to-Speech endpoints. The endpoints page (https://docs.cloud.google.com/text-to-speech/docs/endpoints) marks them as supported in the following locations.

| Location | Description |
|----------|-------------|
| `global` | Global |
| `us` | US multi-region |
| `eu` | EU multi-region |
| `europe-west2` | London, United Kingdom |
| `asia-northeast1` | Tokyo, Japan |
| `asia-southeast1` | Singapore |

### Supported output formats

| API method | Format |
|------------|--------|
| `StreamingSynthesize` (streaming) | `PCM`, `ALAW`, `MULAW`, `OGG_OPUS` |
| `SynthesizeSpeech` (synchronous) | `LINEAR16`, `ALAW`, `MP3`, `MULAW`, `OGG_OPUS` |

## Notes

- Punjabi (India) and Chinese (Hong Kong) are in Preview.
- `SynthesizeSpeech` requires an `audio_encoding` value; if you don't specify an encoding, `StreamingSynthesize` uses `PCM`.
- Voice names follow the format `<locale>-<model>-<voice>`; for example, the Kore voice for English (United States) is `en-US-Chirp3-HD-Kore`.
- The source's voice table also has audio demos; the table above groups the same 30 names by the source's Gender column.
- Scripting tips from the source: punctuation sets pacing (periods = longer pause, commas = shorter pause, ellipses `...` = longer deliberate pause, hyphens `-` = brief pause or break in thought); write conversationally with contractions; break long sentences into shorter ones; read the script aloud; re-synthesize and listen critically.
- Audio-demo tables and the Vertex AI Studio / Colab links are omitted.
- Source: https://docs.cloud.google.com/text-to-speech/docs/endpoints (retrieved 2026-12-23; CC BY 4.0)
- Source: https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [chirp3-hd-voice-controls.md](./chirp3-hd-voice-controls.md)
- [gemini-tts.md](./gemini-tts.md)
- [basics.md](./basics.md)
- Supported voices: https://docs.cloud.google.com/text-to-speech/docs/voices
