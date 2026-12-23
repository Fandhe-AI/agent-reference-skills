---
source: https://aistudio.google.com/docs/genie
---

# Interactive world generation (Genie 4)

Genie 4 (`genie-4`) generates a continuous, interactive 16:9 world at 24 fps with 48 kHz stereo audio over the Interactions API, steered by `WASD` / arrow keys and mid-stream text events. Paid tier only.

## Signature / Usage

Create the interaction and a session token on a server (JavaScript):

```javascript
import { GoogleGenAI } from '@google/genai';

const serverAi = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});

export async function createWorldSession() {
  const interaction = await serverAi.interactions.create({
    model: 'genie-4',
    api_version: 'v1beta',
  });
  const { auth_token } = await serverAi.interactions.authTokens.create(
    interaction.id,
    { api_version: 'v1beta' }
  );
  // Return ONLY { interactionId, authToken } to the browser
  return { interactionId: interaction.id, authToken: auth_token };
}
```

Connect from the browser over WebRTC, seed the world, steer it with keys, and end the session with `complete()`:

```javascript
import { GoogleGenAI } from '@google/genai';

const WORLD_PROMPT =
  'Immersive first-person POV standing on a cobblestone canal bridge inside ' +
  'a vibrant, thick-impasto post-impressionist oil painting of a starry ' +
  'riverside village at twilight. Swirling cobalt-blue sky currents and ' +
  'glowing golden cafe lanterns shimmer with living, tactile brushstroke ' +
  'textures that ripple gently in the breeze, with a wooden rowboat moored ' +
  'at the stone steps ahead. Audio: Gentle water lapping against the stone ' +
  'steps, leaves rustling in a soft evening breeze, footsteps on cobblestone.';

// Native movement & camera keys trained directly into Genie 4
const NATIVE_KEY_MAP = {
  KeyW: 'key_w',
  KeyA: 'key_a',
  KeyS: 'key_s',
  KeyD: 'key_d',
  ArrowUp: 'arrow_up',
  ArrowDown: 'arrow_down',
  ArrowLeft: 'arrow_left',
  ArrowRight: 'arrow_right',
};

// Custom gameplay verbs mapped on the client to mid-session text inputs
const CUSTOM_KEY_PROMPTS = {
  KeyE: 'Make heavy snow fall across the painted village',
  KeyQ: 'Burst bright golden fireworks above the village rooftops',
};

async function startWorld(interactionId, authToken, videoElement) {
  const clientAi = new GoogleGenAI({ apiKey: authToken, apiVersion: 'v1beta' });
  const session = await clientAi.interactions.connect(
    interactionId,
    { transport: 'webrtc', api_version: 'v1beta' },
    { timeout_ms: 30000 }
  );

  // Attach <video id="world-video" autoplay playsinline></video>
  session.transport.setVideoElement(videoElement);

  // Consume server lifecycle and error events in the background
  (async () => {
    for await (const event of session.receive()) {
      if (event.event_type === 'error') {
        console.error('Genie 4 stream error:', event.error);
      }
    }
  })();

  // Seed the world (initial generation takes ~5-9 seconds before frame 1)
  await session.send({
    event_type: 'world_setup',
    world_prompt: { text: WORLD_PROMPT },
  });

  // Helper: repeat mid-session text prompts briefly so the next world step picks them up
  function triggerWorldEvent(promptText) {
    let sent = 0;
    const timer = setInterval(() => {
      session.send(promptText).catch(() => clearInterval(timer));
      if (++sent >= 10) clearInterval(timer);
    }, 150);
  }

  window.addEventListener('keydown', (e) => {
    if (e.repeat) return;
    if (NATIVE_KEY_MAP[e.code]) {
      session.send({
        event_type: 'user_action',
        action: 'key_down',
        input: NATIVE_KEY_MAP[e.code],
      });
    } else if (CUSTOM_KEY_PROMPTS[e.code]) {
      triggerWorldEvent(CUSTOM_KEY_PROMPTS[e.code]);
    }
  });

  window.addEventListener('keyup', (e) => {
    if (NATIVE_KEY_MAP[e.code]) {
      session.send({
        event_type: 'user_action',
        action: 'key_up',
        input: NATIVE_KEY_MAP[e.code],
      });
    }
  });

  return {
    stop: async () => {
      await session.complete();
    },
  };
}
```

Connect over WebSocket (Node.js), steer with `user_action`, and stop billing with `complete()`:

```javascript
import { GoogleGenAI } from '@google/genai';
import * as fs from 'node:fs';

const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  apiVersion: 'v1beta',
});
const interaction = await ai.interactions.create({
  model: 'genie-4',
  api_version: 'v1beta',
});

const session = await ai.interactions.connect(
  interaction.id,
  { transport: 'websocket', api_version: 'v1beta' },
  { timeout_ms: 30000 }
);

await session.send({
  event_type: 'world_setup',
  world_prompt: {
    text: 'Immersive first-person POV standing on a cobblestone canal bridge inside a vibrant, thick-impasto post-impressionist oil painting of a starry riverside village at twilight. Audio: Gentle water lapping against the stone steps, leaves rustling in a soft evening breeze, footsteps on cobblestone.',
  },
});

let frameCount = 0;
for await (const event of session.receive()) {
  if (event.event_type === 'step.delta' && event.delta?.type === 'video') {
    frameCount += 1;
    if (frameCount === 1 && event.delta.data) {
      fs.writeFileSync(
        'frame_001.jpg',
        Buffer.from(event.delta.data, 'base64')
      );
      await session.send({
        event_type: 'user_action',
        action: 'key_down',
        input: 'key_w',
      });
    }
    if (frameCount === 72) {
      await session.complete();
    }
  } else if (event.event_type === 'interaction.completed') {
    break;
  }
}
```

Initialize the world (first event of a session):

```json
{
  "event_type": "world_setup",
  "world_prompt": {
    "text": "First-person POV standing in front of an espresso machine. An empty ceramic mug rests on the drip tray beneath the spout. A glowing \"brew\" button is visible on the front panel."
  }
}
```

## Options / Props

| Client event / method | Description |
|-----------------------|-------------|
| `world_setup` | Sent exactly once: `world_prompt` and/or a 16:9 `reference_image` (top-level field). |
| `user_action` | `action`: `key_down`, `key_up`, `key_click`; `input`: `key_w` / `key_a` / `key_s` / `key_d` (move), `arrow_up` / `arrow_down` / `arrow_left` / `arrow_right` (camera). `key_e` and `space` are accepted but have no built-in behavior. |
| `input` | Mid-session text for events or dialogue; `send("...")` with a plain string wraps it in an `input` event. |
| `complete()` | Ends server-side generation and billing. |
| `cancel()` | Aborts generation immediately. |
| `detach()` | Disconnects only; generation is not explicitly completed. |

## Notes

- Always call `complete()` (or `cancel()`): closing the tab, `detach()`, or exiting Python's `async with` does not stop server-side generation or billing, and there is no session resumption.
- Transports: WebRTC (`transport: 'webrtc'`, browser JavaScript; keep seed images under 48 KB because of the 64 KB data channel limit) or WebSocket (`transport: 'websocket'`; the Python default, Node.js, and browsers). WebSocket delivers `step.delta` events with base64 JPEG frames and 48 kHz stereo PCM.
- Pricing per the guide: 240 video output tokens per frame (about $0.10 per second).
- Latency: about 5-9 seconds before the first frame, 0.2-0.5 seconds for `user_action`, 1-2 seconds for `input` text. Repeat a one-off text prompt 10 times at 150 ms intervals so the next planning step picks it up.
- Limits: 120-second session cap (visual stability may degrade past 60-90 seconds), object permanence degrades after about 8 seconds off-screen, fixed 16:9 1280x720 output, no live microphone / webcam input, no tool calling or structured output. Served from the United States, Western Europe, and Japan.
- Source: https://aistudio.google.com/docs/genie (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/genie-prompting (fetched 2026-12-23) for prompt and key-binding patterns (summarized only).

## Related

- [Video generation with Gemini Omni](./omni.md)
- [Live Interactions API (interaction-scoped `auth_tokens`)](../live-realtime/live-interactions.md)
