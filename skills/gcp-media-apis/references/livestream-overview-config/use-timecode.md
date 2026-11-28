---
source: https://docs.cloud.google.com/livestream/docs/how-to/use-timecode
---

# Use Timecode with the Live Stream API

The timecode feature passes timecode inputs, provided as in-band data, into playback manifests so you can synchronize internal media workflows with live stream content (for example, matching independently generated metadata annotations or aligning internal broadcast content with the API output). Timecode data must comply with SMPTE 12M (ST 12-2:2008). For H264, it is carried in the picture timing SEI message; for H265, in the timecode SEI message.

## Signature / Usage

### Use embedded timecode

Add `timecodeConfig` (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.channels#Channel.FIELDS.timecode_config) to the `Channel` resource:

```text
"timecodeConfig": {
  "source": "EMBEDDED_TIMECODE"
}
```

By default the UTC timezone is used to interpret the timecode. To use a different timezone, set `timeZone` or `utcOffset`:

```text
"timecodeConfig": {
  "source": "EMBEDDED_TIMECODE",

  "timeZone": {"id": "America/Los_Angeles"}
  // or
  "utcOffset": "-28800s" // -8 hours from UTC
}
```

The default value for the `source` field is `MEDIA_TIMESTAMP`. Daylight Savings Time is taken into account when setting the `timeZone` field.

### Include timecode in output manifests

Set `useTimecodeAsTimeline` to `true` for each output manifest:

```text
"manifests": [
  {
    "key": "manifest_hls",
    "file_name": "manifest.m3u8",
    "type": "HLS",
    "muxStreams": ["mux_720p", "mux_540p"],
    "useTimecodeAsTimeline": true
  },
  {
    "key": "manifest_dash",
    "file_name": "manifest.mpd",
    "type": "DASH",
    "muxStreams": ["mux_720p", "mux_540p"],
    "useTimecodeAsTimeline": true
  }
]
```

### HLS manifest file

For HLS live streams, timecode is emitted as a `#EXT-X-PROGRAM-DATE-TIME` tag for each segment in the media M3U8 manifest file:

```text
#EXTM3U
#EXT-X-VERSION:7
#EXT-X-TARGETDURATION:2
#EXT-X-MEDIA-SEQUENCE:0
#EXT-X-DISCONTINUITY-SEQUENCE:0
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:25.529Z
#EXTINF:1.265922
720p60_h264_ts-0000000000.ts
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:26.795Z
#EXTINF:2.000000
720p60_h264_ts-0000000001.ts
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:28.795Z
#EXTINF:2.000000
720p60_h264_ts-0000000002.ts
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:30.795Z
#EXTINF:2.000000
720p60_h264_ts-0000000003.ts
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:32.795Z
#EXTINF:2.000000
720p60_h264_ts-0000000004.ts
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:34.795Z
#EXTINF:2.000000
720p60_h264_ts-0000000005.ts
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:36.795Z
#EXTINF:2.000000
720p60_h264_ts-0000000006.ts
#EXT-X-PROGRAM-DATE-TIME:2023-04-21T21:49:38.795Z
```

### DASH manifest file

For DASH live streams, the `availabilityStartTime` attribute in the MPD manifest file is set to the initial timecode (the source shows only the opening `<MPD>` tag):

```text
<MPD xmlns="urn:mpeg:dash:schema:mpd:2011" profiles="urn:mpeg:dash:profile:isoff-live:2011"
 type="dynamic" minBufferTime="PT4S" mediaPresentationDuration="PT0H0M473.262S"
 availabilityStartTime="2023-05-19T17:44:16.881Z">
```

Both `#EXT-X-PROGRAM-DATE-TIME` and `availabilityStartTime` contain timecode data generated following ISO8601 format `YYYY-MM-DDThh:mm:ss[.mmm]TZD` (`hh` 00 through 23, AM/PM not included; `mmm` 000 through 999; `TZD` is the time zone designator, Z for UTC or `±hh:mm` for how far ahead or behind UTC).

## Options / Props

### How an SEI timecode is interpreted (input received at `2021-12-06T21:00:00Z` UTC)

| Time zone ID | SEI timecode | Interpreted as in local time | Interpreted as in UTC |
| --- | --- | --- | --- |
| `UTC` | `16:30:00;10` | `2021-12-06T16:30:00.333+00:00` | `2021-12-06T16:30:00.333Z` |
| `America/Los_Angeles` | `16:30:00;10` | `2021-12-05T16:30:00.333-08:00` | `2021-12-06T00:30:00.333Z` |
| `America/New_York` | `16:30:00;10` | `2021-12-05T16:30:00.333-05:00` | `2021-12-05T21:30:00.333Z` |
| `Asia/Bangkok` | `16:30:00;10` | `2021-12-06T16:30:00.333+07:00` | `2021-12-06T09:30:00.333Z` |
| `America/Los_Angeles` | `03:30:00;10` | `2021-12-06T03:30:00.333-08:00` | `2021-12-06T11:30:00.333Z` |
| `Asia/Bangkok` | `03:30:00;10` | `2021-12-07T03:30:00.333+07:00` | `2021-12-06T20:30:00.333Z` |

## Notes

- Embedded timecode is parsed from the first video frame, and output media timestamps are advanced frame by frame afterward. There is no resynchronization between input and output times until the input stream is disconnected and reconnected.
- Because the video timestamp is replaced by the timestamp generated from the timecode, channel events must follow the timecode clock to be executed at the specified time.
- Timing can be aligned on redundant streams if the timecode generator in the production pipeline is the same or locked on both the primary and backup contribution encoders.
- A picture timing SEI timecode contains time only (`16:30:00;10`). To include timecode in output manifests, both date and time are required, such as the full datetime (`2021-12-06T16:30:00.333Z`) or epoch time (`1638837000333`). The API assumes the incoming input stream is live or near live and uses the time zone in the channel's `timecodeConfig` to interpret the SEI timecode to be as close, but not later than, the current time as possible.
- The interpretation table assumes the API receives the input stream at the current time `2021-12-06T21:00:00Z` in UTC; the interpreted times are never later than that time.
- The timecode fragments are `text` fences: the source blocks are JSON fragments (one contains `//` comments, and the manifest sample uses the snake_case `file_name` as written in the source).
- The HLS and DASH manifest samples are indented blocks in the source; they are `text` fences here (the DASH block is only the opening `<MPD>` tag, not a whole document).
- Source: https://docs.cloud.google.com/livestream/docs/how-to/use-timecode (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [livestream-configurations.md](./livestream-configurations.md)
- [scte-ad-break-markers.md](./scte-ad-break-markers.md)
