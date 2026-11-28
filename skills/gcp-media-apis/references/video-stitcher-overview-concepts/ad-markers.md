---
source: https://docs.cloud.google.com/video-stitcher/docs/concepts/ad-markers
---

# Ad Markers

The Video Stitcher API identifies ad break boundaries by ad markers in a livestream's source HLS/DASH manifest and stitches ads within an ad break for every session of the livestream. Markers are standard SCTE-35 signals.

## Signature / Usage

### Ad tag macro replacement from SCTE-35

For `time_signal`, the first segmentation UPID `private_data` is a base64-encoded JSON string. If the ad tag URI is `https://example.com?key=[foo]` and `private_data` is `eyJmb28iOiJiYXIifQ==` (base64 of `{"foo":"bar"}`), the API requests `https://example.com?key=bar`.

### Google Ad Manager macros

The `adTagUri` registered on the live config must contain the chosen macro.

```text
AD_TAG_URI&macro=%%SPLICE_INSERT_EVENT_ID%%
```

With `splice_insert_event_id` set to `123`, the API uses:

```text
AD_TAG_URI&macro=123
```

### HLS: EXT-X-DATERANGE

Adapted (not in the official docs): quoted the `START-DATE` and `END-DATE` placeholders.

```text
#EXT-X-DATERANGE:ID="111",START-DATE="START_DATE",SCTE35-OUT=0xFC302000000000000000FFF00F050000006F7FFF7E002932E0000000000000235EE5EF
...
#EXT-X-DATERANGE:ID="111",START-DATE="START_DATE",END-DATE="END_DATE",SCTE35-IN=0xFC302000000000000000FFF00F050000006F7F7F7E002932E0000000000000D56C4036
```

### HLS: EXT-X-CUE-OUT and EXT-X-CUE-IN

```text
#EXT-OATCLS-SCTE35:/DBBAAAAAAAAAP/wBQb+AAaXgAArAilDVUVJAAAAb3//AAApMuAMFXslJUFEX1RBR19JRCUlOnRhZy0xfTQAALOJefk=
#EXT-X-CUE-OUT:30
...
#EXT-X-CUE-IN
```

### DASH: urn:scte:scte35:2014:xml+bin

```text
  <Period start="PT444334H55M0.010S" id="break-1">
    <EventStream schemeIdUri="urn:scte:scte35:2014:xml+bin" timescale="90000">
      <Event presentationTime="0" duration="5400000" id="1">
        <Signal xmlns="urn:scte:scte35:2014:xml+bin">
          <Binary xmlns="urn:scte:scte35:2014:xml+bin">/DBTAAAAAAAAAP/wBQb+AAaXgAA9AjtDVUVJAAAAAH//AABSZcAMJ3siJSVBRF9UQUdfSUQlJSI6InRhZy0xIiwiZGFzaCI6InRydWUifTQAABxkspA=</Binary>
        </Signal>
      </Event>
    </EventStream>
    ...
  </Period>
```

### DASH: urn:scte:scte35:2013:xml

```text
  <Period start="PT444334H55M0.010S" id="break-1">
    <EventStream timescale="90000" schemeIdUri="urn:scte:scte35:2013:xml">
      <Event duration="5400000">
        <scte35:SpliceInfoSection protocolVersion="0" ptsAdjustment="140429" tier="4095">
          <scte35:SpliceInsert spliceEventId="1" spliceEventCancelIndicator="false" outOfNetworkIndicator="true" spliceImmediateFlag="false" uniqueProgramId="1" availNum="1" availsExpected="1">
            <scte35:Program><scte35:SpliceTime ptsTime="5672624400"/></scte35:Program>
            <scte35:BreakDuration autoReturn="true" duration="5400000"/>
          </scte35:SpliceInsert>
        </scte35:SpliceInfoSection>
      </Event>
    </EventStream>
    ...
  </Period>
```

### Early ad break notification (EABN), HLS with EXT-X-CUE-OUT

```text
#EXTM3U
#EXT-X-TARGETDURATION:4
#EXT-X-VERSION:7
#EXT-X-PROGRAM-DATE-TIME:2020-11-08T21:11:20.976Z
#EXT-X-MEDIA-SEQUENCE:239959
#EXT-X-DISCONTINUITY-SEQUENCE:2
#EXT-OATCLS-SCTE35:0xFC303...
#EXT-X-CUE-OUT:ID="2415919105",X-TYPE="EABN",DURATION=29.988
#EXTINF:4.000,
1028/segment_239959.ts
#EXTINF:4.000,
1028/segment_239960.ts
#EXT-OATCLS-SCTE35:0xFC303...
#EXT-X-CUE-OUT:ID="2415919105",DURATION=29.988
#EXTINF:4.000,
1028/segment_239961.ts
#EXTINF:4.000,
1028/segment_239962.ts
#EXTINF:4.000,
1028/segment_239963.ts
...
#EXT-X-CUE-IN:ID="2415919105"
#EXTINF:4.000,
1028/segment_239968.ts
```

## Notes

- Corrected from the official docs (HLS: EXT-X-DATERANGE): the source writes `START-DATE=START_DATE` and `END-DATE=END_DATE` without quotes. In RFC 8216 section 4.3.2.7 (EXT-X-DATERANGE), `START-DATE` is "A quoted-string containing the ISO-8601 date at which the Date Range begins" and `END-DATE` is "A quoted-string containing the ISO-8601 date at which the Date Range ends", and the source's own EABN sample writes `START-DATE="2020-11-08T21:11:28.976Z"`, so the placeholders were quoted (`START-DATE="START_DATE"`, `END-DATE="END_DATE"`). Source: https://www.rfc-editor.org/rfc/rfc8216 (retrieved 2026-11-28)
- Supported SCTE-35 commands: `splice_insert` and `time_signal`. With `time_signal`, you can provide additional arbitrary metadata for the ad break in the first segmentation unique program identifier (UPID).
- The API expects `segmentation_upid_type` to be `0x0C` (`MPU()`); the `private_data` in the `MPU()` should be a base64-encoded JSON string.
- Reserved JSON keys: `%%AD_TAG_ID%%` specifies the ad tag for the ad break (it should be one of the keys in the live session's `adTagMacros`); `%%SLATE_ID%%` specifies the slate for the ad break (it must match a slate already created in the same Google Cloud project). All other key value pairs in the UPID payload are used for ad tag macro replacement.
- HLS `#EXT-X-DATERANGE`: the `SCTE35-OUT` attribute indicates the immediate start splice point of an ad break and `SCTE35-IN` the immediate end splice point; both values are expected to be hex-encoded.
- HLS `#EXT-X-CUE-OUT` indicates the immediate start of an ad break and `#EXT-X-CUE-IN` the immediate end. An `#EXT-OATCLS-SCTE35` tag can carry the SCTE-35 message, base64-encoded. The source also shows the form without an SCTE-35 message (`#EXT-X-CUE-OUT:DURATION=30`).
- Supported DASH `schemeIdUri` values for an SCTE-35 event stream: `urn:scte:scte35:2014:xml+bin` (SCTE-35 messages in base64-encoded binary) and `urn:scte:scte35:2013:xml` (SCTE-35 messages in clear XML).
- HLS early ad break notification: the playlist must use `#EXT-X-DATERANGE` or `EXT-X-CUE-OUT` as the ad marker and repeat a cue-out ad marker. The EABN cue-out has `X-TYPE` `EABN` and a required `DURATION` (with `#EXT-X-DATERANGE`, `START-TIME` indicates the actual or planned ad break start time). The immediate cue-out at the actual start of the break must have the same `ID` as the EABN cue-out (with `#EXT-X-DATERANGE`, its `START-TIME` must equal the segment's media time at which it is inserted).
- DASH early ad break notification: the manifest must repeat the ad marker Event in the `Main Period` (notifies the API of an upcoming ad break) and in the `Ad Break Period` (indicates the immediate start of the ad break).
- The `#EXT-X-DATERANGE` tag only applies to the next segment in the variant playlist, even when `START-DATE` does not match the segment timestamp.
- If the duration of an `EXT-X-CUE-OUT` tag is specified, it takes precedence over the SCTE-35 message duration. Otherwise the SCTE-35 duration is used.
- DASH: only multi-period manifests are supported. An ad break is a `Period` with an event stream containing a cue-out; no cue-in is required. With several cue-out events in a break period, only the first is used and its presentation time is ignored.
- Live ad tags are processed synchronously on the cue-out, which can cause many ad tag requests and long playback delays on highly populated streams; EABN gives the API time to prepare ads.
- The source also shows a full EABN `#EXT-X-DATERANGE` HLS sample manifest and a full DASH EABN `MPD` sample; they are omitted here.
- The source's DASH sample manifests keep `...` elisions, so they are in `text` fences.
- Supported GAM macros: https://support.google.com/admanager/answer/13049027
- Source: https://docs.cloud.google.com/video-stitcher/docs/concepts/ad-markers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [ad-metadata.md](./ad-metadata.md)
- [best-practices.md](./best-practices.md)
- [troubleshooting.md](./troubleshooting.md)
