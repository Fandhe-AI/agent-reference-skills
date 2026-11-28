---
source: https://docs.cloud.google.com/livestream/docs/scte-ad-break-markers
---

# SCTE-35 Ad Break Markers

The Live Stream API supports two methods for inserting ad breaks into a live stream: creating an ad break channel event (https://docs.cloud.google.com/livestream/docs/how-to/create-channel-events#ad-break-event) and inserting an in-band SCTE-35 command. This page describes the in-band SCTE-35 command used for ad breaks. Ad markers are carried on the input stream and must be compliant with the SCTE-35 specification "Digital Program Insertion Cueing Message For Cable".

## Signature / Usage

### HLS manifest file

For HLS, each splice command generates a `#EXT-X-CUE-OUT/#EXT-X-CUE-OUT-CONT/#EXT-X-CUE-IN` marker in the manifest playlist. The splice command also generates a `#EXT-OATCLS-SCTE35` entry with the SCTE-35 data encoded in base64 format. Excerpt of the source's playlist, from the segments before the break to the first `#EXT-X-CUE-OUT-CONT`:

```text
#EXT-X-PROGRAM-DATE-TIME:2023-05-19T17:44:44.143Z
#EXTINF:4.000000
720p60_h264_fmp4-0000000007.m4s
#EXT-X-PROGRAM-DATE-TIME:2023-05-19T17:44:48.143Z
#EXTINF:1.212833
720p60_h264_fmp4-0000000008.m4s
#EXT-OATCLS-SCTE35:/DAlAAAAAAAAAP/wFAVDE1agf+//yBysA/4APcxQAAAAAAAAXhEvvQ==
#EXT-X-CUE-OUT:45.000000
#EXT-X-PROGRAM-DATE-TIME:2023-05-19T17:44:49.356Z
#EXTINF:2.787167
720p60_h264_fmp4-0000000009.m4s
#EXT-X-CUE-OUT-CONT:ElapsedTime=2.787167,Duration=45.000000,SCTE35=/DAlAAAAAAAAAP/wFAVDE1agf+//yBysA/4APcxQAAAAAAAAXhEvvQ==
```

The end of the same playlist, where the break ends with `#EXT-X-CUE-IN` (the repeated `#EXT-X-CUE-OUT-CONT` segments in between are left out):

```text
#EXT-X-PROGRAM-DATE-TIME:2023-05-19T17:45:32.143Z
#EXTINF:2.000000
720p60_h264_fmp4-0000000020.m4s
#EXT-X-CUE-OUT-CONT:ElapsedTime=44.787167,Duration=45.000000,SCTE35=/DAlAAAAAAAAAP/wFAVDE1agf+//yBysA/4APcxQAAAAAAAAXhEvvQ==
#EXT-X-PROGRAM-DATE-TIME:2023-05-19T17:45:34.143Z
#EXTINF:0.212833
720p60_h264_fmp4-0000000021.m4s
#EXT-X-CUE-IN
#EXT-X-PROGRAM-DATE-TIME:2023-05-19T17:45:34.358Z
#EXTINF:3.784522
720p60_h264_fmp4-0000000022.m4s
```

### DASH manifest file

For DASH, each splice command generates a new period with an `<EventStream>` section in the MPD file. Excerpt of the end of the source's `<Period>` (its `<AdaptationSet>` elements for video, audio and WebVTT captions are left out):

```text
  <EventStream timescale="1000000" schemeIdUri="urn:scte:scte35:2013:xml">
    <Event duration="45000000" id="1684475755">
      <SpliceInfoSection xmlns="http://www.scte.org/schemas/35">
        <SpliceInsert outOfNetworkIndicator="true" spliceImmediateFlag="true">
          <BreakDuration autoReturn="true" duration="45000000"/>
        </SpliceInsert>
      </SpliceInfoSection>
    </Event>
  </EventStream>
</Period>
```

## Notes

- SCTE-35 data can be carried on an MPEG-TS elementary data stream using an elementary stream type equal to `0x86`. Only SRT input streams can be used to ingest inband SCTE-35 commands.
- The Live Stream API parses all PIDs in the TS elementary stream.
- Within the list of SCTE-35 commands, the Live Stream API supports the `splice_insert` command as defined in SCTE-35.
- The manifests are indented blocks in the source; each fence is one contiguous run of one source block, in a `text` fence because the runs are fragments.
- Received in-band SCTE-35 commands are logged as `scte35CommandReceived` platform logs; see [logging.md](./logging.md).
- Source: https://docs.cloud.google.com/livestream/docs/scte-ad-break-markers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/livestream/docs/how-to/logging (`scte35CommandReceived` logs; retrieved 2026-11-28)

## Related

- [logging.md](./logging.md)
- [overview.md](./overview.md)
