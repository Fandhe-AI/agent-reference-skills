---
source: https://docs.cloud.google.com/video-intelligence/docs/streaming/streaming
---

# Streaming API for video files and archived data (Beta)

How to retrieve analyses of a video stream from a discrete file or archived data with the `StreamingVideoIntelligenceService` (gRPC, `v1p3beta1`). The feature is Beta (Pre-GA). For live streams see the live streaming overview.

## Signature / Usage

Split a video file into chunks and stream each chunk with gRPC, sending multiple messages to the streaming service. The first message can only contain a `StreamingVideoConfig` message; all subsequent messages must contain only video data. The service returns a `StreamingAnnotateVideoResponse` with `StreamingVideoAnnotationResults` for the `StreamingFeature` set in the config. Write the binary data directly to the stream; no base64 conversion is needed.

To check whether a video format that is not listed as supported can be streamed, decode it through a named pipe with `ffmpeg` (PNG images at 0.2 fps). If it decodes successfully, you can stream it.

`ffmpeg` waits on the named pipe until a writer opens it, so the reader and the writer run in two terminals.

Terminal 1 (reader): create the named pipe and start `ffmpeg`. It decodes what arrives on the pipe into `output_%04d.png` files in the current directory.

Adapted (not in the official docs): the `$ ` shell prompts are removed, and the source's single block is split: this block is the reader (Terminal 1), and the `cat` line is the next block (Terminal 2).

```bash
mkfifo /tmp/inpipe
ffmpeg -i /tmp/inpipe -r 0.2 output_%04d.png
```

Terminal 2 (writer): while `ffmpeg` waits, write the video file into the pipe. Replace `FILE_NAME` with the path of the video file.

Adapted (not in the official docs): the `$ ` shell prompt is removed and the source's `[FILE NAME]` placeholder is written as the quoted `"FILE_NAME"`, so a path with spaces stays one argument.

```bash
cat "FILE_NAME" > /tmp/inpipe
```

## Options / Props

### Supported video formats

| Format | Notes |
|--------|-------|
| MTS, FLV | All MTS, FLV video formats are supported. |
| MP4 (MPEG4), MOV, 3GP | The MOOV atom must be at the beginning of the file. Use `ffmpeg -i input_file.mp4 -c copy -map 0 -movflags faststart output_file.mp4` to move it. |
| MKV, WebM | Cues must be at the beginning of the file. Use `mkclean --keep-cues --optimize in.mkv out.mkv` and `mkclean --keep-cues --optimize --doctype 4 in.webm out.webm` to move them. |

## Notes

- Source: https://docs.cloud.google.com/video-intelligence/docs/streaming/streaming (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Beta: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Features of the streaming API: Analyze labels, Detect shot changes, Detect explicit content, Stream annotation to storage, Track objects. With Vertex AI AutoML: Action recognition, Video classification, Object tracking.
- The source recommends keeping the size of your video chunks to less than 10 MB.
- You can also specify a Cloud Storage bucket for your results (see `StreamingAnnotateVideoResponse` in the `v1p3beta1` RPC reference).
- The Vertex AI AutoML features belong to the `gcp-agent-platform-ml` skill.
- Corrected from the official docs: the source shows one `bash` block, `$ mkfifo /tmp/inpipe` / `$ ffmpeg -i /tmp/inpipe -r 0.2 output_%04d.png` / `$ cat [FILE NAME] > /tmp/inpipe`. The `$ ` prompts would run as a command named `$`, the unquoted `[FILE NAME]` is split into two words, and `ffmpeg` blocks on opening the pipe until a writer opens it (opening a FIFO for reading waits for a writer), so the `cat` line never runs in the same shell. The prompts are removed, the placeholder is quoted, and the writer runs in a second terminal; the `mkfifo`, `ffmpeg` and `cat` commands and flags are unchanged.

## Related

- [live-streaming-overview.md](./live-streaming-overview.md)
