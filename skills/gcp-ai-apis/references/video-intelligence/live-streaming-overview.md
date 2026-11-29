---
source: https://docs.cloud.google.com/video-intelligence/docs/streaming/live-streaming-overview
---

# Live video streaming overview (Beta)

Overview of annotating a video stream from standard live streaming protocols with the Video Intelligence API Streaming API, using the open source AIStreamer ingestion library. The feature is Beta (Pre-GA).

## Signature / Usage

The source page has no code. The block below is taken from the streaming page of this category ([streaming.md](./streaming.md)); it checks whether a video file can be decoded from a named pipe (decoding to PNG images at 0.2 fps), which the source uses to determine whether a video format can be streamed to the same Streaming API.

```bash
$ mkfifo /tmp/inpipe
$ ffmpeg -i /tmp/inpipe -r 0.2 output_%04d.png
$ cat [FILE NAME] > /tmp/inpipe
```

## Notes

- The GitHub link `https://github.com/google/aistreamer/tree/master/ingestion` is the source's own link to the repository's default branch (`master`), not to a commit or tag; no commit is pinned here, so the linked files can change after the retrieval date (2026-11-28).
- Beta: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Supported live features: Live Label Detection, Live Shot Change Detection, Live Explicit Content Detection, Live Object Detection and Tracking.
- The AIStreamer ingestion library (https://github.com/google/aistreamer/tree/master/ingestion) provides open source interfaces and example code to connect to the Video Intelligence API Streaming API. It supports HTTP Live Streaming (HLS, an HTTP based media streaming and communication protocol), Real Time Streaming Protocol (RTSP, a network control protocol for streaming media servers, used with Real Time Protocol (RTP) and Real Time Control Protocol (RTCP)) and Real Time Messaging Protocol (RTMP, a protocol for streaming audio, video, and data over the Internet).
- AIStreamer examples listed by the source: Live Streaming (HLS, RTSP and RTMP), Docker and Kubernetes, Live Label Detection, Live Shot Change Detection, Live Explicit Content Detection, Live Object Detection and Tracking.
- Code architecture: `client` (Python and C++ client libraries for connecting to Video Intelligence), `env` (Docker example for AIStreamer ingestion), `proto` (proto definitions and gRPC interface for Video Intelligence).
- Third-party dependencies: Bazel (build and test tool with multi-language support), gRPC (high performance, open-source universal RPC framework), Protobuf (language-neutral, platform-neutral, extensible mechanism for serializing structured data), rules_protobuf (Bazel rules for building protocol buffers and gRPC services), glog (C++ implementation of the Google logging module), gflags (C++ library that implements command-line flags processing), ffmpeg (cross-platform solution to record, convert and stream audio and video), gStreamer (cross-platform multimedia processing and streaming framework).
- The `$ ` prompt prefixes and the `[FILE NAME]` placeholder in the fence are as written in the streaming page.
- This is Video Intelligence streaming; it is separate from the Live Stream API (`gcp-media-apis`).
- Snippet taken from https://docs.cloud.google.com/video-intelligence/docs/streaming/streaming
- Source: https://docs.cloud.google.com/video-intelligence/docs/streaming/live-streaming-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [streaming.md](./streaming.md)
