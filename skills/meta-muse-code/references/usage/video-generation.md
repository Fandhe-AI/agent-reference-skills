---
source: https://dev.meta.ai/docs/muse-code/video-generation
---

# Create videos

Ask Muse Code for a clip, a scene or a short film, and it makes the video with [Muse Video 2](https://dev.meta.ai/docs/muse-video) and saves the MP4 in your project. Video creation is built into Muse Code 1.5.0 and later; no plugin or separate video service is needed.

## Signature / Usage

Check your version with `muse --version`, then start a session in your project:

```bash
cd /path/to/your/project
muse
```

Describe one scene: what happens, who is in it, the style, the camera and the mood. Add the length and shape if they matter:

```text
Make a 10-second clip of a golden retriever chasing a frisbee along a
beach at sunset. Low tracking shot, warm light, the sound of waves.
Save it for the hero section of my landing page.
```

Guide a video with images from your project when something must look specific:

```text
Make a 15-second clip of the mascot in assets/mascot.png waving from
the doorway of the shop in assets/storefront.jpg. Keep the mascot's
colors exactly as in the image.
```

Match a voice from a WAV file, and say whose voice each file is:

```text
Make a 6-second clip of the robot in assets/robot.png on a lighthouse
balcony, saying "The storm is coming" in the voice from
audio/narrator.wav. No music.
```

Use the generated file in your project:

```text
Add the beach clip to the hero section as a muted, looping background
video, with the first frame as the poster image.
```

## Options / Props

| What to state | Values |
| --- | --- |
| Length | 4 to 30 seconds per clip. Without a length, you get 10 seconds. |
| Shape | 16:9 (the default), 9:16, 4:3, 3:4, 1:1 or 21:9. |
| Reference images | Up to 20 (PNG, JPEG, GIF or WebP). Muse Code says in its prompt what each one is for. |
| Voice files | Up to 5 WAV files from your project. |

## Notes

- Billing: on a [subscription](https://dev.meta.ai/docs/muse-code/subscriptions), each video comes out of your usage allowance. With a [pay-as-you-go API key](https://dev.meta.ai/docs/muse-code/auth#api-keys), each video is billed at [Muse Video 2's rates](https://dev.meta.ai/docs/pricing-rate-limits#muse-video-pricing), including any video it edits or continues.
- If your account can't use Muse Video 2, Muse Code tells you so and doesn't start a video. Muse Video 2 isn't covered by [zero data retention (ZDR)](https://dev.meta.ai/help/policies-and-privacy/zero-data-retention), so a team with ZDR turned on can't create videos in Muse Code.
- Muse Code writes the prompt for Muse Video 2 and calls its video tool, which asks for your approval if your [approval mode](https://dev.meta.ai/docs/muse-code/permissions#approval-modes) requires it. The render takes a few minutes, and Muse Code shows its progress while you wait.
- Films and stories: each clip is one shot. For a film or a story, Muse Code writes a storyline of several shots, generates each one, checks frames of each result and regenerates weak shots, then joins them into one film with ffmpeg. That takes much longer than a single clip. To steer each shot yourself, ask for one clip at a time and [continue each clip](./video-editing-recovery.md) from the last.
- Generated or code: Muse Code generates footage for live-action or cinematic video (scenes, clips, b-roll and trailers). For a video that explains or teaches, or that shows on-screen text, data, diagrams or a UI, it writes code that renders the video instead, so the text and numbers come out exact and you get source that you can edit. To get the other approach, say so in your request.
- To design a character or a first frame before you spend time on video, [generate the image first](./image-generation.md), check it, then ask for a video that uses it. To open the clip on an image you made, ask Muse Code to start the video exactly on that image.
- To reuse a song or a line exactly as recorded, rather than only the voice, say so.
- Each video is saved as one MP4 file in `generated_videos/` in your project, and Muse Code tells you its path.
- The Muse Video API itself is not covered by this skill (meta-model-api).
- Source: https://dev.meta.ai/docs/muse-code/video-generation (retrieved 2026-12-24)

## Related

- [video-editing-recovery.md](./video-editing-recovery.md)
- [image-generation.md](./image-generation.md)
- [Build a site with the image and video tools](../../samples/image-video-site.md)
