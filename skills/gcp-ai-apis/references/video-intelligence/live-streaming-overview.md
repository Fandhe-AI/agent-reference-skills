---
source: https://docs.cloud.google.com/video-intelligence/docs/streaming/live-streaming-overview
---

# Live video streaming overview (Beta)

Overview of annotating a video stream from standard live streaming protocols with the Video Intelligence API Streaming API, using the open source AIStreamer ingestion library. The feature is Beta (Pre-GA).

## Signature / Usage

The source page has no code. The blocks below are taken from the streaming page of this category ([streaming.md](./streaming.md)); they check whether a video file can be decoded from a named pipe (decoding to PNG images at 0.2 fps), which the source uses to determine whether a video format can be streamed to the same Streaming API.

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

## Notes

- The GitHub link `https://github.com/google/aistreamer/tree/master/ingestion` is the source's own link to the repository's default branch (`master`), not to a commit or tag; no commit is pinned here, so the linked files can change after the retrieval date (2026-11-28).
- Beta: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Supported live features: Live Label Detection, Live Shot Change Detection, Live Explicit Content Detection, Live Object Detection and Tracking.
- The AIStreamer ingestion library (https://github.com/google/aistreamer/tree/master/ingestion) provides open source interfaces and example code to connect to the Video Intelligence API Streaming API. It supports HTTP Live Streaming (HLS, an HTTP based media streaming and communication protocol), Real Time Streaming Protocol (RTSP, a network control protocol for streaming media servers, used with Real Time Protocol (RTP) and Real Time Control Protocol (RTCP)) and Real Time Messaging Protocol (RTMP, a protocol for streaming audio, video, and data over the Internet).
- AIStreamer examples listed by the source: Live Streaming (HLS, RTSP and RTMP), Docker and Kubernetes, Live Label Detection, Live Shot Change Detection, Live Explicit Content Detection, Live Object Detection and Tracking.
- Code architecture: `client` (Python and C++ client libraries for connecting to Video Intelligence), `env` (Docker example for AIStreamer ingestion), `proto` (proto definitions and gRPC interface for Video Intelligence).
- Third-party dependencies: Bazel (build and test tool with multi-language support), gRPC (high performance, open-source universal RPC framework), Protobuf (language-neutral, platform-neutral, extensible mechanism for serializing structured data), rules_protobuf (Bazel rules for building protocol buffers and gRPC services), glog (C++ implementation of the Google logging module), gflags (C++ library that implements command-line flags processing), ffmpeg (cross-platform solution to record, convert and stream audio and video), gStreamer (cross-platform multimedia processing and streaming framework).
- Corrected from the official docs: the streaming page shows one `bash` block, `$ mkfifo /tmp/inpipe` / `$ ffmpeg -i /tmp/inpipe -r 0.2 output_%04d.png` / `$ cat [FILE NAME] > /tmp/inpipe`. The `$ ` prompts would run as a command named `$`, the unquoted `[FILE NAME]` is split into two words, and `ffmpeg` blocks on opening the pipe until a writer opens it (opening a FIFO for reading waits for a writer), so the `cat` line never runs in the same shell. The prompts are removed, the placeholder is quoted, and the writer runs in a second terminal; the `mkfifo`, `ffmpeg` and `cat` commands and flags are unchanged.
- This is Video Intelligence streaming; it is separate from the Live Stream API (`gcp-media-apis`).
- Snippet taken from https://docs.cloud.google.com/video-intelligence/docs/streaming/streaming
- Source: https://docs.cloud.google.com/video-intelligence/docs/streaming/live-streaming-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [streaming.md](./streaming.md)
