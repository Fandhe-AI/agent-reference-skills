---
source: https://dev.meta.ai/docs/muse-code/video-generation
---

# Continue, edit and recover videos

Continue a clip into the next shot, edit or restyle a video, recover an interrupted render, and work within the limits of [Muse Video 2](https://dev.meta.ai/docs/muse-video) in Muse Code.

## Signature / Usage

To continue a clip, describe what happens next. To edit one, say what to change: restyle it, swap an object or a character, add an effect, or change the camera.

```text
Continue the beach clip: the dog drops the frisbee at its owner's feet
and the camera pulls back to show the whole beach. Then make a second
version of the first clip as a hand-painted watercolor.
```

Recover an interrupted video by its existing job instead of asking for a new one:

```text
Check the video job you started. If it finished, download it instead
of generating the clip again.
```

## Options / Props

| Video to continue or edit | How to refer to it |
| --- | --- |
| One Muse Code made earlier in the session | Describe which one, such as "the beach clip". Muse Code passes it to Muse Video 2 by its job ID, so nothing is uploaded again. |
| Your own footage | Give Muse Code the path to an MP4 or MOV file. |

Requirements for your own footage:

| Item | Requirement |
| --- | --- |
| Format | [Input video](https://dev.meta.ai/docs/muse-video#input-video) at exactly 24 fps, in one of Muse Video 2's output sizes and without rotation metadata. Muse Code converts your clip with ffmpeg first, so install [ffmpeg](https://ffmpeg.org/download.html) before you ask. |
| Each clip | At least 4 seconds long and under 50 MiB. |
| All video in one request | At most 30 seconds in total. |
| A clip you continue | Must have the size of the shape you ask for. |

## Notes

- **Check an existing job before generating again.** Each request for a new video starts a new render, which you pay for even if you only wanted the first one, and interrupting the Muse Code turn doesn't cancel a render the service has already accepted.
- If a video isn't ready when Muse Code stops waiting, or you interrupt the turn after the service has accepted the job, Muse Code reports the job ID. Ask it to check that job or download the finished video.
- A finished video stays on the service for 30 days after its job ends. After that, the job ID no longer works and a new request makes a new video.
- If the service is busy, wait a minute before you ask again. If a request or a job fails, Muse Code shows the reason, such as a clip that isn't 24 fps, so you can fix the input.
- A continuation is only the new clip, so ask Muse Code to join the clips afterwards with a tool such as ffmpeg.
- Edits work better on changes to the whole clip, such as the time of day, the weather or an outfit, than on precise changes to one moment.
- Each request makes one clip of up to 30 seconds. Characters and voices can drift from one clip to the next, so pass the same reference images and voice files on every clip of a longer piece.
- Music restarts on each continuation, so for a longer piece, ask for no music and add a score afterwards.
- Source: https://dev.meta.ai/docs/muse-code/video-generation (retrieved 2026-12-24)

## Related

- [video-generation.md](./video-generation.md)
- [image-generation.md](./image-generation.md)
- [3d-asset-limits-recovery.md](./3d-asset-limits-recovery.md)
