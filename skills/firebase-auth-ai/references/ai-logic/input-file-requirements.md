---
source: https://firebase.google.com/docs/ai-logic/input-file-requirements
---

# Input file requirements

Supported file types, MIME types, and limits for multimodal input to a `GenerativeModel`. Every file needs its `mimeType` and either inline data or a URL.

## Signature / Usage

Inline data is base64-encoded in transit, which increases its size. **The total request size limit is 20 MB.**

When a prompt has several images that you want to refer to, index them:

```text
image 1
image 2
image 3

Write a blogpost about my day using image 1 and image 2. Then, give me ideas
for tomorrow based on image 3.
```

## Options / Props

### URL types by Gemini API provider

| Provider | Accepted URLs |
| --- | --- |
| Gemini Developer API | YouTube video URL of a public or unlisted video, one per request |
| Agent Platform Gemini API | Cloud Storage for Firebase URL (file public, or readable by the signed-in user or client); Google Cloud Storage URL (file public; use the `https://storage.googleapis.com/BUCKET_NAME/PATH/TO/FILE` format for a bucket in another project); Browser/HTTP URL (publicly readable media, or a published Google Drive or Workspace file); YouTube video URL of a public or unlisted video |

### Supported MIME types and limits

| Input | MIME types | Maximum per request |
| --- | --- | --- |
| Images | `image/png`, `image/jpeg`, `image/webp` | 3,000 files |
| Video | `video/x-flv`, `video/quicktime`, `video/mpeg`, `video/mpegps`, `video/mpg`, `video/mp4`, `video/webm`, `video/wmv`, `video/3gpp` | 10 files |
| Audio | `audio/aac`, `audio/flac`, `audio/mp3`, `audio/m4a`, `audio/mpeg`, `audio/mpga`, `audio/mp4`, `audio/opus`, `audio/pcm`, `audio/wav`, `audio/webm` | 1 file |
| Documents | `application/pdf`, `text/plain` | 3,000 files, 1,000 pages per file, 50 MB per file |

Gemini 4.x models only also accept these Office and OpenDocument types:

| Extension | MIME type |
| --- | --- |
| `.doc` | `application/msword` |
| `.docx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` |
| `.dotx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.template` |
| `.ppt` | `application/vnd.ms-powerpoint` |
| `.pptx` | `application/vnd.openxmlformats-officedocument.presentationml.presentation` |
| `.xls` | `application/vnd.ms-excel` |
| `.xlsx` | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` |
| `.odt` | `application/vnd.oasis.opendocument.text` |
| `.odp` | `application/vnd.oasis.opendocument.presentation` |
| `.ods` | `application/vnd.oasis.opendocument.spreadsheet` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/input-file-requirements (retrieved 2026-12-23)
- The URL table combines the two provider views of the official page (the Agent Platform view is selected with `?api=vertex`).
- To send large files, the official page suggests the Agent Platform Gemini API, which accepts Cloud Storage URLs.
- The official page refers to a "Timestamp format" section that it does not contain, so no format is given here.
- The official [Live API limits](./live-api-limits-and-specs.md) list `video/mpegs` instead of `video/mpegps`. Both are kept as written.
- The `audio_timestamp` / `generation_config` wording is from the official page. `ai-public.d.ts` in `@firebase/ai` 3.2.0 has no `audio_timestamp` or `audioTimestamp` field.

### Token counting

- **Images**: 258 tokens if both dimensions are 384 pixels or less. Otherwise the image is cropped into tiles (by default the smaller dimension divided by 1.5, kept between 256 and 768 pixels), each resized to 768x768 and counted as 258 tokens. Images are scaled down to fit 3072x3072.
- **Video**: the audio track is split into 1-second chunks of 32 tokens each. Timestamps of the first hour take 5 tokens per frame at 1 fps or below (7 after that), and 9 per frame above 1 fps (11 after that).
- **Documents**: each PDF page is tokenized like an image and priced as Gemini image input.

### Best practices and limitations

- Put a single image, video, or PDF before the text prompt. For text detection in an image, use one image per prompt.
- Use higher-resolution, correctly rotated, sharp images, and include a few examples in the prompt. For long documents, split them into several PDFs; prefer PDFs with real text over scans.
- For video with audio, tell the model in the prompt which timestamp format to use; the official page does not define one (see Notes). For audio-only files, the official page requires `audio_timestamp` in `generation_config`, which the web SDK types do not have (see above), so do not rely on exact timestamps there.
- Models refuse content that violates safety policies, are not precise at locating or counting objects, and may hallucinate on handwriting or low-quality images. They are not suitable for medical images or advice, or for identifying non-celebrities. Non-speech sounds may be misrecognized.

## Related

- [Analyze images](./analyze-images.md)
- [Analyze documents](./analyze-documents.md)
- [Analyze audio](./analyze-audio.md)
