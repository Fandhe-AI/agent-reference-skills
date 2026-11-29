---
source: https://docs.cloud.google.com/speech-to-text/docs/encoding
---

# Audio Encodings

An audio encoding is the manner in which audio data is stored and transmitted. This page lists the encodings Speech-to-Text supports and background on sampling rates, bit depths and compression.

## Signature / Usage

Bit rate of a stereo CD using 16-bit Linear PCM, used in the source to illustrate lossy compression:

```text
44100 * 2 channels * 16 bits = 1411200 bits per second (bps) = 1411 kbps
```

## Options / Props

### Supported audio codecs

| Codec | Name | Lossless | Usage Notes |
|---|---|---|---|
| MP3 | MPEG Audio Layer III | No | MP3 encoding is a Beta feature and only available in v1p1beta1. See the `RecognitionConfig` reference documentation for details. |
| `FLAC` | Free Lossless Audio Codec | Yes | 16-bit or 24-bit required for streams |
| `LINEAR16` | Linear PCM | Yes | 16-bit linear pulse-code modulation (PCM) encoding. The header must contain the sample rate. |
| `MULAW` | μ-law | No | 8-bit PCM encoding |
| `AMR` | Adaptive Multi-Rate Narrowband | No | Sample rate must be 8000 Hz |
| `AMR_WB` | Adaptive Multi-Rate Wideband | No | Sample rate must be 16000 Hz |
| `OGG_OPUS` | Opus encoded audio frames in an Ogg container | No | Sample rate must be one of 8000 Hz, 12000 Hz, 16000 Hz, 24000 Hz, or 48000 Hz |
| `SPEEX_WITH_HEADER_BYTE` | Speex wideband | No | Sample rate must be 16000 Hz |
| `WEBM_OPUS` | WebM Opus | No | Sample rate must be one of 8000 Hz, 12000 Hz, 16000 Hz, 24000 Hz, or 48000 Hz |

## Notes

- An audio format is not equivalent to an audio encoding: WAV audio files define the format of the header of an audio file but are not an audio encoding; WAV files often (but not always) use a linear PCM encoding. Cloud Speech-to-Text supports WAV files with LINEAR16 or MULAW encoded audio.
- FLAC is both a file format and an encoding. A FLAC file must contain the sample rate in the header in order to be submitted to the API; FLAC is the only encoding that requires audio data to include a header, and all other audio encodings specify headerless audio data.
- You are not required to specify the encoding and sample rate for WAV or FLAC files; if omitted, they are determined from the file header. If you specify an encoding or sample rate value that does not match the value in the file header, the API returns an error.
- Source inconsistency: the table says the `LINEAR16` header must contain the sample rate, while the prose says FLAC is the only encoding that requires audio data to include a header and all other encodings specify headerless audio data. Both statements are kept as written.
- Use a lossless encoding such as FLAC or LINEAR16 if you have a choice; FLAC compression level ranges from 0 (fastest) to 8 (smallest file size) without losing information. If file size or transmission matters, use FLAC.
- Lossy formats (MP3, MULAW, AMR, AMR_WB, etc.) are supported but should be avoided when you control the audio, because data loss may degrade accuracy. 16-bit LINEAR16 is far superior to 8-bit uLaw audio.
- Sampling: 16000 Hz is more appropriate than CD's 44,100 Hz for speech. CD audio uses 16-bit depth, DVD Audio 24-bit, most telephony equipment 8-bit.
- The source links `AudioEncoding` in the v1 reference (https://docs.cloud.google.com/speech-to-text/docs/reference/rest/v1/RecognitionConfig#AudioEncoding) and the MP3 beta in v1p1beta1 (https://docs.cloud.google.com/speech-to-text/docs/reference/rest/v1p1beta1/RecognitionConfig#AudioEncoding).
- Source: https://docs.cloud.google.com/speech-to-text/docs/encoding (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [best-practices.md](./best-practices.md)
- [overview.md](./overview.md)
