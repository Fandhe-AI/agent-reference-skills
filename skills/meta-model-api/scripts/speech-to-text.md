---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md
---

# Speech-to-text commands

Stream, dictate, or upload audio with the transcription scripts of the cookbook.

Do the [setup](./setup.md) first, and work in `06_muse_voice/01_voice_api_fundamentals/`.

## Install

```bash
pip install websockets requests
```

## Convert audio

```bash
ffmpeg -i input.mp3 -ac 1 -ar 24000 -sample_fmt s16 sample.wav
```

## Stream a recording

```bash
python transcribe_stream.py sample.wav
```

## Dictate from a microphone

```bash
pip install sounddevice
python transcribe_stream.py --mic
```

## Label the speakers

```bash
python transcribe_stream.py meeting.wav --mode DIARIZATION
```

```bash
python transcribe_file.py interview.wav --mode DIARIZATION
```

## Bias the transcription

```bash
python transcribe_stream.py standup.wav --keywords Anaya --keywords Kolkata
python transcribe_file.py interview.wav --language-bias english
```

## Notes

- The `.wav` and `.mp3` names are placeholders for your own recordings: mono, 16-bit, 24 kHz.
- For 16 kHz input, `transcribe_stream.py` also needs `--encoding PCM_16KHZ`.
- Streaming a file takes as long as the recording. `transcribe_file.py` uploads as fast as the connection allows.
- `--mic` sends what the microphone hears to the API until you press Ctrl-C.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/transcribe_stream.py (commit a734562; retrieved 2026-12-23)
